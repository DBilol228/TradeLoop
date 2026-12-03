# Примеры реального кода и разбор

[Главный документ](../../PROJECT_TECHNICAL_DOCUMENTATION_RU.md)

Это дословные выдержки текущего приложения, не рекомендации и не новые изменения. Числа строк относятся к срезу. Полные HTTP-обработчики и схемы также доступны в API.md.

## create_access_token  Источник: [app/core/security.py:20](../../app/core/security.py#L20)  JWT содержит только subject, срок и версию. Параметр token_version нужен для отзыва старых сеансов после reset. Подпись не шифрует payload.  ```python
def create_access_token(user_id: int, token_version: int = 0) -> str:
    expires_at = datetime.now(timezone.utc) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": str(user_id),
        "exp": expires_at,
        "ver": token_version
    }

    return jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

bearer = HTTPBearer(auto_error=False)

```

## lock_trade_listings  Источник: [app/services/trading.py:52](../../app/services/trading.py#L52)  Обе вещи блокируются в порядке ID, populate_existing обновляет уже загруженные ORM-объекты. Это часть атомарного обмена; сам helper не выполняет commit.  ```python
def lock_trade_listings(db, trade):
    listings = db.scalars(
        select(Listing).where(
            Listing.id.in_([
                trade.offered_listing_id,
                trade.requested_listing_id
            ])
        ).order_by(Listing.id).with_for_update()
        .execution_options(populate_existing=True)
    ).all()
    if len(listings) != 2:
        raise HTTPException(status_code=409, detail="Trade listings unavailable")
    return listings

```

## compare_values  Источник: [app/services/trading.py:171](../../app/services/trading.py#L171)  Decimal-арифметика сравнивает оценки владельцев. Ветвь нулевой максимальной стоимости исключает деление на ноль. Модель ИИ не участвует.  ```python
def compare_values(db, first_listing_id, second_listing_id):
    if first_listing_id == second_listing_id:
        raise HTTPException(
            status_code=400,
            detail="Choose two different listings"
        )
    first = db.get(Listing, first_listing_id)
    second = db.get(Listing, second_listing_id)
    if first is None or second is None:
        raise HTTPException(status_code=404, detail="Listing not found")
    first_value = first.estimated_value
    second_value = second.estimated_value
    difference = abs(first_value - second_value)
    highest_value = max(first_value, second_value)
    if highest_value == 0:
        percentage = Decimal("0")
    else:
        percentage = difference / highest_value * Decimal("100")
    closeness = int(
        (Decimal("100") - percentage).quantize(Decimal("1"))
    )
    return {
        "offered_value": first_value,
        "requested_value": second_value,
        "value_difference": difference,
        "percentage_difference": percentage.quantize(Decimal("0.01")),
        "closeness_score": closeness,
        "currency": "USD"
    }
```

## matches_preferences  Источник: [app/services/matching.py:7](../../app/services/matching.py#L7)  Отсутствие предпочтений трактуется как согласие на любой тип. Подкатегория необязательна. Condition оценивается отдельно, что важно для интерпретации score.  ```python
def matches_preferences(preferences, listing):
    if not preferences:
        return True
    return any(
        preference.category_id == listing.category_id
        and (
            preference.subcategory_id is None
            or preference.subcategory_id == listing.subcategory_id
        )
        for preference in preferences
    )

```

## save_image  Источник: [app/services/uploads.py:13](../../app/services/uploads.py#L13)  Ограниченное чтение, распознавание формата по содержимому, лимит пикселей, новый RGB/RGBA и имя UUID. Sync Pillow/disk внутри async — найденный риск производительности.  ```python
async def save_image(
    file: UploadFile,
    folder_name: Literal["listings", "avatars"]
):
    try:
        content = await file.read(MAX_FILE_SIZE + 1)
    finally:
        await file.close()
    if not content:
        raise HTTPException(status_code=400, detail="Empty file")
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="Maximum image size is 5 MB")
    extensions = {
        "JPEG": ".jpg",
        "PNG": ".png",
        "WEBP": ".webp"
    }
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(BytesIO(content)) as image:
                image_format = image.format
                if image_format not in extensions:
                    raise HTTPException(
                        status_code=400,
                        detail="Only JPEG, PNG and WebP images are allowed"
                    )
                if image.width * image.height > MAX_PIXELS:
                    raise HTTPException(
                        status_code=400,
                        detail="Image dimensions are too large"
                    )
                image.load()
                clean_image = image.convert(
                    "RGB" if image_format == "JPEG" else "RGBA"
                )
        output = BytesIO()
        clean_image.save(output, format=image_format)
    except (
        UnidentifiedImageError,
        OSError,
        ValueError,
        Image.DecompressionBombError,
        Image.DecompressionBombWarning
    ):
        raise HTTPException(status_code=400, detail="Invalid image")
    folder = MEDIA_DIR / folder_name
    folder.mkdir(parents=True, exist_ok=True)
    filename = uuid4().hex + extensions[image_format]
    path = folder / filename
    try:
        path.write_bytes(output.getvalue())
    except OSError:
        path.unlink(missing_ok=True)
        raise HTTPException(status_code=500, detail="Could not save image")
    return path, f"/media/{folder_name}/{filename}"

```

## create_review  Источник: [app/routers/reviews.py:16](../../app/routers/reviews.py#L16)  Участник и completed status проверяются сервером. Recipient не принимается от клиента, а вычисляется как второй участник. UNIQUE дополнительно защищает от повторов.  ```python
def create_review(trade_id: int, data: ReviewCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    trade = participant_trade(db, trade_id, user, lock=True)
    if trade.status != "completed":
        raise HTTPException(409, detail="Reviews require a completed exchange")
    if db.scalar(select(Review.id).where(Review.trade_id == trade_id, Review.author_id == user.id)) is not None:
        raise HTTPException(409, detail="Review already submitted")
    recipient_id = trade.receiver_id if user.id == trade.sender_id else trade.sender_id
    review = Review(trade_id=trade_id, author_id=user.id, recipient_id=recipient_id, rating=data.rating, comment=data.comment)
    db.add(review)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, detail="Review already submitted")
    return db.scalar(select(Review).where(Review.id == review.id).options(joinedload(Review.author)))


```

