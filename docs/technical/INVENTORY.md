# Инвентаризация исходного кода и зависимостей

[Главный документ](../../PROJECT_TECHNICAL_DOCUMENTATION_RU.md)

Статический анализ не равен выполнению всех ветвей. SHA-256 фиксирует состояние файла на момент аудита. Секретный .env и содержимое пользовательских данных не включены.

## `app/__init__.py`

Строк: 0; SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## `app/core/__init__.py`

Строк: 0; SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## `app/core/config.py`

Строк: 36; SHA-256: `d1275e389223b73b5b7bac4a56fad3f90c3942e54a3f6648eacc7a608ed6d9a7`.

- ClassDef `Settings` — [app/core/config.py:7](../../app/core/config.py#L7).
## `app/core/security.py`

Строк: 84; SHA-256: `3d659e99c554a1cb49dd0d86de762021e5b6cfa4f1a368030b4e2538b8c086b5`.

- FunctionDef `hash_password` — [app/core/security.py:14](../../app/core/security.py#L14).
- FunctionDef `verify_password` — [app/core/security.py:17](../../app/core/security.py#L17).
- FunctionDef `create_access_token` — [app/core/security.py:20](../../app/core/security.py#L20).
- FunctionDef `get_current_user` — [app/core/security.py:39](../../app/core/security.py#L39).
- FunctionDef `require_admin` — [app/core/security.py:76](../../app/core/security.py#L76).
## `app/database/__init__.py`

Строк: 0; SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## `app/database/base.py`

Строк: 4; SHA-256: `37d085d920e5ccf7f88ec53610b6edd79037062ad86474cf72673c05f45f30e6`.

- ClassDef `Base` — [app/database/base.py:3](../../app/database/base.py#L3).
## `app/database/database.py`

Строк: 26; SHA-256: `89486d0567844cc1d545b82cdeff46e7637a85ad63ed36d319804c3357af6e96`.

- FunctionDef `get_db` — [app/database/database.py:21](../../app/database/database.py#L21).
## `app/database/migrations/env.py`

Строк: 39; SHA-256: `4d77fa4c23cb4d14a9465e64e319f78fbdd5aca4c4f3b70f64317b72ea32042c`.

- FunctionDef `run_migrations_offline` — [app/database/migrations/env.py:13](../../app/database/migrations/env.py#L13).
- FunctionDef `run_migrations_online` — [app/database/migrations/env.py:25](../../app/database/migrations/env.py#L25).
## `app/database/migrations/versions/0001_existing_users.py`

Строк: 27; SHA-256: `fad0720ddc171b238dd526735ba22d0f6a8716a4b59bba9f1ce9f8cfe9eafdd9`.

- FunctionDef `upgrade` — [app/database/migrations/versions/0001_existing_users.py:10](../../app/database/migrations/versions/0001_existing_users.py#L10).
- FunctionDef `downgrade` — [app/database/migrations/versions/0001_existing_users.py:26](../../app/database/migrations/versions/0001_existing_users.py#L26).
## `app/database/migrations/versions/55409bfb527f_add_listing_reports.py`

Строк: 51; SHA-256: `fc572f81f46049a2a3b8e3737a63f4d34b7aa4c6d088a21b69fbc52fd8f91592`.

- FunctionDef `upgrade` — [app/database/migrations/versions/55409bfb527f_add_listing_reports.py:21](../../app/database/migrations/versions/55409bfb527f_add_listing_reports.py#L21).
- FunctionDef `downgrade` — [app/database/migrations/versions/55409bfb527f_add_listing_reports.py:46](../../app/database/migrations/versions/55409bfb527f_add_listing_reports.py#L46).
## `app/database/migrations/versions/9e8d6db64fa2_add_admin_pause_flag.py`

Строк: 32; SHA-256: `7de370fb97e64d8ac5b39001c4f6251fa2a345fcaba0a7b2592e7805fbb78a0a`.

- FunctionDef `upgrade` — [app/database/migrations/versions/9e8d6db64fa2_add_admin_pause_flag.py:21](../../app/database/migrations/versions/9e8d6db64fa2_add_admin_pause_flag.py#L21).
- FunctionDef `downgrade` — [app/database/migrations/versions/9e8d6db64fa2_add_admin_pause_flag.py:28](../../app/database/migrations/versions/9e8d6db64fa2_add_admin_pause_flag.py#L28).
## `app/database/migrations/versions/a1d52e3b7890_add_trade_messages.py`

Строк: 26; SHA-256: `0d29980d7551d4b87da0e202a0de8d11f860b24f3ea385c3a013d8b27e934996`.

- FunctionDef `upgrade` — [app/database/migrations/versions/a1d52e3b7890_add_trade_messages.py:11](../../app/database/migrations/versions/a1d52e3b7890_add_trade_messages.py#L11).
- FunctionDef `downgrade` — [app/database/migrations/versions/a1d52e3b7890_add_trade_messages.py:25](../../app/database/migrations/versions/a1d52e3b7890_add_trade_messages.py#L25).
## `app/database/migrations/versions/aed6ba947c71_create_remaining_tradeloop_tables.py`

Строк: 208; SHA-256: `fe970804fc1eef3dfc3e7d238a4ccc3f1fedd5b4d5833d19eacff94b8774f64c`.

- FunctionDef `upgrade` — [app/database/migrations/versions/aed6ba947c71_create_remaining_tradeloop_tables.py:21](../../app/database/migrations/versions/aed6ba947c71_create_remaining_tradeloop_tables.py#L21).
- FunctionDef `downgrade` — [app/database/migrations/versions/aed6ba947c71_create_remaining_tradeloop_tables.py:178](../../app/database/migrations/versions/aed6ba947c71_create_remaining_tradeloop_tables.py#L178).
## `app/database/migrations/versions/b2e63f4c8901_add_trade_reviews.py`

Строк: 28; SHA-256: `e431c0a4f2cfa147a62829f44acd804baddb85ac36b8b6d55e1dea68b92aa60e`.

- FunctionDef `upgrade` — [app/database/migrations/versions/b2e63f4c8901_add_trade_reviews.py:11](../../app/database/migrations/versions/b2e63f4c8901_add_trade_reviews.py#L11).
- FunctionDef `downgrade` — [app/database/migrations/versions/b2e63f4c8901_add_trade_reviews.py:27](../../app/database/migrations/versions/b2e63f4c8901_add_trade_reviews.py#L27).
## `app/database/migrations/versions/bd2a4820a00a_describe_the_change.py`

Строк: 32; SHA-256: `b4dccf2a6d980ccb9bf7d1feb61ca50e429e51410e858665ae52355dec41a150`.

- FunctionDef `upgrade` — [app/database/migrations/versions/bd2a4820a00a_describe_the_change.py:21](../../app/database/migrations/versions/bd2a4820a00a_describe_the_change.py#L21).
- FunctionDef `downgrade` — [app/database/migrations/versions/bd2a4820a00a_describe_the_change.py:28](../../app/database/migrations/versions/bd2a4820a00a_describe_the_change.py#L28).
## `app/database/migrations/versions/c810d2cb4c96_add_email_verification_and_password_.py`

Строк: 42; SHA-256: `ccb5d72a1d425178153d9fb01fbf0b25931f3da7c63efcddb4597b82d461a15d`.

- FunctionDef `upgrade` — [app/database/migrations/versions/c810d2cb4c96_add_email_verification_and_password_.py:21](../../app/database/migrations/versions/c810d2cb4c96_add_email_verification_and_password_.py#L21).
- FunctionDef `downgrade` — [app/database/migrations/versions/c810d2cb4c96_add_email_verification_and_password_.py:33](../../app/database/migrations/versions/c810d2cb4c96_add_email_verification_and_password_.py#L33).
## `app/main.py`

Строк: 53; SHA-256: `d116ca0ebaeb09e9118cf29ad5279c321c491e4261c607e627ce080404fb2782`.

- FunctionDef `homepage` — [app/main.py:49](../../app/main.py#L49).
## `app/models/__init__.py`

Строк: 12; SHA-256: `6b6b4b3ff90134433ec048a6cfb54b6e32e5d067f2cc9f3db85ccae24b3fe05a`.

## `app/models/category.py`

Строк: 18; SHA-256: `09aca34fcc4d6935e5840ee843ead27f83dc386eaa4054ac9844ba5f02b5bed1`.

- ClassDef `Category` — [app/models/category.py:5](../../app/models/category.py#L5).
- ClassDef `Subcategory` — [app/models/category.py:12](../../app/models/category.py#L12).
## `app/models/favorite.py`

Строк: 13; SHA-256: `12d9b82b153d9b68c883de19bd5eed934aa5c887df74a4a24ff647ed1f664d46`.

- ClassDef `Favorite` — [app/models/favorite.py:6](../../app/models/favorite.py#L6).
## `app/models/listing.py`

Строк: 57; SHA-256: `3bf5960dcdc2de20213aac576768f77eafc7c85d9d87858cd4edfd5fb1e94d28`.

- ClassDef `Listing` — [app/models/listing.py:16](../../app/models/listing.py#L16).
- ClassDef `ListingImage` — [app/models/listing.py:45](../../app/models/listing.py#L45).
- ClassDef `ListingPreference` — [app/models/listing.py:51](../../app/models/listing.py#L51).
## `app/models/message.py`

Строк: 21; SHA-256: `f2b8b39a006ee5a631e12e390140a4a5cd594ec211dc4740ff2793cdfec88e8b`.

- ClassDef `TradeMessage` — [app/models/message.py:8](../../app/models/message.py#L8).
## `app/models/notification.py`

Строк: 20; SHA-256: `ac217d871b9eeaa6800ce19aeacb0b9df40f6b8e2389848f2bb3d79683820738`.

- ClassDef `Notification` — [app/models/notification.py:12](../../app/models/notification.py#L12).
## `app/models/product.py`

Строк: 9; SHA-256: `b55547f858c62ddd527a6b12073c1156139f863f3363a24e0f69bd1915fc3518`.

- ClassDef `ProductDetail` — [app/models/product.py:5](../../app/models/product.py#L5).
## `app/models/property.py`

Строк: 24; SHA-256: `469aee2a3cfdd5d56cfe461acef4d5d15a395005dd991d64e282e59885042c4d`.

- ClassDef `PropertyDetail` — [app/models/property.py:6](../../app/models/property.py#L6).
## `app/models/report.py`

Строк: 18; SHA-256: `6235d02eed1c90d908027bf227da26d8d1731ed6a8a22bca4c907d8ecd9005f0`.

- ClassDef `Report` — [app/models/report.py:6](../../app/models/report.py#L6).
## `app/models/review.py`

Строк: 23; SHA-256: `a7806ad4612464661ddde6a5ddf0e588eb58e1d93e768880e87b43642f30377e`.

- ClassDef `Review` — [app/models/review.py:7](../../app/models/review.py#L7).
## `app/models/trade.py`

Строк: 38; SHA-256: `4961968d1441cd3be8dddd47b9cebb6f7602d50340d6ddf23fc5a4fe47495300`.

- ClassDef `Trade` — [app/models/trade.py:14](../../app/models/trade.py#L14).
## `app/models/user.py`

Строк: 27; SHA-256: `6a4fbed9f187a536f947029cc6e51586666bf5aee6d7c70f8bdc97d49284db26`.

- ClassDef `User` — [app/models/user.py:6](../../app/models/user.py#L6).
## `app/models/vehicle.py`

Строк: 21; SHA-256: `fe31c6421a6b83797c9e0b6adf0cf6576a03fa6e2e6da52e6278cb0585d53c3b`.

- ClassDef `VehicleDetail` — [app/models/vehicle.py:6](../../app/models/vehicle.py#L6).
## `app/routers/__init__.py`

Строк: 0; SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## `app/routers/account.py`

Строк: 48; SHA-256: `fcae69d24c623e5399959b361c69350011c8c8b2fe274621b4f263d53aa40969`.

- FunctionDef `client_ip` — [app/routers/account.py:14](../../app/routers/account.py#L14).
- FunctionDef `forgot_password` — [app/routers/account.py:19](../../app/routers/account.py#L19).
- FunctionDef `reset_password` — [app/routers/account.py:29](../../app/routers/account.py#L29).
- FunctionDef `request_verification` — [app/routers/account.py:36](../../app/routers/account.py#L36).
- FunctionDef `verify_email` — [app/routers/account.py:45](../../app/routers/account.py#L45).
## `app/routers/admin.py`

Строк: 158; SHA-256: `9095be099ef7adaabaf91dd7745b2262bad47502d2107a3f1255e07335068bf5`.

- FunctionDef `get_users` — [app/routers/admin.py:25](../../app/routers/admin.py#L25).
- FunctionDef `change_user_status` — [app/routers/admin.py:34](../../app/routers/admin.py#L34).
- FunctionDef `get_admin_listings` — [app/routers/admin.py:61](../../app/routers/admin.py#L61).
- FunctionDef `moderate_listing` — [app/routers/admin.py:87](../../app/routers/admin.py#L87).
- FunctionDef `get_admin_trades` — [app/routers/admin.py:114](../../app/routers/admin.py#L114).
- FunctionDef `get_statistics` — [app/routers/admin.py:130](../../app/routers/admin.py#L130).
- FunctionDef `count` — [app/routers/admin.py:131](../../app/routers/admin.py#L131).
## `app/routers/assistant.py`

Строк: 19; SHA-256: `dfe9d23781816db751565d29bf2ce3bd676184bb8b633b0724a28b1970a006fa`.

- FunctionDef `assistant_status` — [app/routers/assistant.py:13](../../app/routers/assistant.py#L13).
- FunctionDef `chat` — [app/routers/assistant.py:18](../../app/routers/assistant.py#L18).
## `app/routers/auth.py`

Строк: 67; SHA-256: `21efe287bfbf3ed66680c05739d178cf108bfe71fe323c51844372bcda6a5ea3`.

- FunctionDef `register` — [app/routers/auth.py:15](../../app/routers/auth.py#L15).
- FunctionDef `login` — [app/routers/auth.py:44](../../app/routers/auth.py#L44).
- FunctionDef `read_current_user` — [app/routers/auth.py:64](../../app/routers/auth.py#L64).
## `app/routers/categories.py`

Строк: 178; SHA-256: `8c8ae04c5bd54e16d389876921555008932a6995f8c35c8c65b582d368a03837`.

- FunctionDef `get_categoriies` — [app/routers/categories.py:14](../../app/routers/categories.py#L14).
- FunctionDef `create_category` — [app/routers/categories.py:20](../../app/routers/categories.py#L20).
- FunctionDef `get_subcategories` — [app/routers/categories.py:36](../../app/routers/categories.py#L36).
- FunctionDef `create_subcategory` — [app/routers/categories.py:46](../../app/routers/categories.py#L46).
- FunctionDef `update_category` — [app/routers/categories.py:68](../../app/routers/categories.py#L68).
- FunctionDef `delete_category` — [app/routers/categories.py:95](../../app/routers/categories.py#L95).
- FunctionDef `update_subcategory` — [app/routers/categories.py:130](../../app/routers/categories.py#L130).
- FunctionDef `delete_subcategory` — [app/routers/categories.py:156](../../app/routers/categories.py#L156).
## `app/routers/favorites.py`

Строк: 76; SHA-256: `c30aff840ba76e4d34107fa8ecc7178ddf9a5359ddbf14a4ea0540883e19d905`.

- FunctionDef `add_favorite` — [app/routers/favorites.py:15](../../app/routers/favorites.py#L15).
- FunctionDef `get_favorites` — [app/routers/favorites.py:40](../../app/routers/favorites.py#L40).
- FunctionDef `remove_favorite` — [app/routers/favorites.py:61](../../app/routers/favorites.py#L61).
## `app/routers/listings.py`

Строк: 442; SHA-256: `a3264b03965a9d5c435128aaf6a1ab98cb893979419ea7d9ac84ab267a9592b7`.

- FunctionDef `delete_image_file` — [app/routers/listings.py:32](../../app/routers/listings.py#L32).
- FunctionDef `get_owned_listing` — [app/routers/listings.py:41](../../app/routers/listings.py#L41).
- FunctionDef `save_listing` — [app/routers/listings.py:54](../../app/routers/listings.py#L54).
- FunctionDef `update_details` — [app/routers/listings.py:66](../../app/routers/listings.py#L66).
- FunctionDef `listing_page` — [app/routers/listings.py:83](../../app/routers/listings.py#L83).
- FunctionDef `check_category` — [app/routers/listings.py:90](../../app/routers/listings.py#L90).
- FunctionDef `create_listing` — [app/routers/listings.py:104](../../app/routers/listings.py#L104).
- FunctionDef `get_listings` — [app/routers/listings.py:151](../../app/routers/listings.py#L151).
- FunctionDef `get_my_listings` — [app/routers/listings.py:252](../../app/routers/listings.py#L252).
- FunctionDef `update_product` — [app/routers/listings.py:265](../../app/routers/listings.py#L265).
- FunctionDef `update_vehicle` — [app/routers/listings.py:273](../../app/routers/listings.py#L273).
- FunctionDef `update_property` — [app/routers/listings.py:281](../../app/routers/listings.py#L281).
- FunctionDef `update_preferences` — [app/routers/listings.py:289](../../app/routers/listings.py#L289).
- FunctionDef `update_listing_status` — [app/routers/listings.py:300](../../app/routers/listings.py#L300).
- FunctionDef `get_similar_listings` — [app/routers/listings.py:314](../../app/routers/listings.py#L314).
- FunctionDef `get_listing` — [app/routers/listings.py:337](../../app/routers/listings.py#L337).
- FunctionDef `update_listing` — [app/routers/listings.py:344](../../app/routers/listings.py#L344).
- FunctionDef `delete_listing` — [app/routers/listings.py:356](../../app/routers/listings.py#L356).
- AsyncFunctionDef `upload_listing_images` — [app/routers/listings.py:381](../../app/routers/listings.py#L381).
- FunctionDef `delete_listing_image` — [app/routers/listings.py:423](../../app/routers/listings.py#L423).
## `app/routers/matches.py`

Строк: 18; SHA-256: `eccbb157a00f5bc69ce405f387371ad5e05aa548d58c32f73c1d4155f006bffc`.

- FunctionDef `get_matches` — [app/routers/matches.py:12](../../app/routers/matches.py#L12).
## `app/routers/messages.py`

Строк: 77; SHA-256: `f3c6e382cef6105837e575162b80961499017bcffe6d1db933224cabbd0e8d4c`.

- FunctionDef `participant_trade` — [app/routers/messages.py:14](../../app/routers/messages.py#L14).
- FunctionDef `unread_messages` — [app/routers/messages.py:25](../../app/routers/messages.py#L25).
- FunctionDef `get_messages` — [app/routers/messages.py:35](../../app/routers/messages.py#L35).
- FunctionDef `send_message` — [app/routers/messages.py:50](../../app/routers/messages.py#L50).
- FunctionDef `read_messages` — [app/routers/messages.py:70](../../app/routers/messages.py#L70).
## `app/routers/notifications.py`

Строк: 77; SHA-256: `87d670103effaddd7d67a709bf06308336d9b162c98df3192a5e71ec79c300e0`.

- FunctionDef `get_notifications` — [app/routers/notifications.py:13](../../app/routers/notifications.py#L13).
- FunctionDef `get_unread_count` — [app/routers/notifications.py:34](../../app/routers/notifications.py#L34).
- FunctionDef `mark_all_as_read` — [app/routers/notifications.py:47](../../app/routers/notifications.py#L47).
- FunctionDef `mark_as_read` — [app/routers/notifications.py:61](../../app/routers/notifications.py#L61).
## `app/routers/products.py`

Строк: 77; SHA-256: `d7dbda25b801d9b3de410a075c4acea4a30ebed1a9c44434165448449908ed83`.

- FunctionDef `get_products` — [app/routers/products.py:15](../../app/routers/products.py#L15).
## `app/routers/properties.py`

Строк: 93; SHA-256: `bef4bfdc752963a16fb01d6490861342c5aafdf0febb05388233c82541352d26`.

- FunctionDef `get_properties` — [app/routers/properties.py:15](../../app/routers/properties.py#L15).
## `app/routers/reports.py`

Строк: 43; SHA-256: `a4eef5bb87120ae89e5e19e2ce84c635aa1939d6d6cd20f3c183114e041ae4d7`.

- FunctionDef `create_report` — [app/routers/reports.py:16](../../app/routers/reports.py#L16).
- FunctionDef `my_reports` — [app/routers/reports.py:27](../../app/routers/reports.py#L27).
- FunctionDef `admin_reports` — [app/routers/reports.py:31](../../app/routers/reports.py#L31).
- FunctionDef `decide_report` — [app/routers/reports.py:37](../../app/routers/reports.py#L37).
## `app/routers/reviews.py`

Строк: 47; SHA-256: `a43e50648b56d0d3678ed77ec9278e02f6642e900a6f0ef5812f70a4c827cb33`.

- FunctionDef `create_review` — [app/routers/reviews.py:16](../../app/routers/reviews.py#L16).
- FunctionDef `trade_reviews` — [app/routers/reviews.py:34](../../app/routers/reviews.py#L34).
- FunctionDef `user_reviews` — [app/routers/reviews.py:40](../../app/routers/reviews.py#L40).
## `app/routers/trades.py`

Строк: 125; SHA-256: `15eb8dcc03f78a20f1836c2a040219f6921736173a11a5569a1c75414c4b6816`.

- FunctionDef `send_trade_offer` — [app/routers/trades.py:16](../../app/routers/trades.py#L16).
- FunctionDef `get_trades` — [app/routers/trades.py:31](../../app/routers/trades.py#L31).
- FunctionDef `get_trade` — [app/routers/trades.py:55](../../app/routers/trades.py#L55).
- FunctionDef `compare_listings` — [app/routers/trades.py:77](../../app/routers/trades.py#L77).
- FunctionDef `save_trade_action` — [app/routers/trades.py:84](../../app/routers/trades.py#L84).
- FunctionDef `accept_trade` — [app/routers/trades.py:96](../../app/routers/trades.py#L96).
- FunctionDef `reject_trade` — [app/routers/trades.py:104](../../app/routers/trades.py#L104).
- FunctionDef `cancel_trade` — [app/routers/trades.py:112](../../app/routers/trades.py#L112).
- FunctionDef `confirm_trade` — [app/routers/trades.py:120](../../app/routers/trades.py#L120).
## `app/routers/users.py`

Строк: 159; SHA-256: `61f12ced0b73ae0ed7187846418c0118a6c8d778f598c085af2d83adfb7806dc`.

- FunctionDef `get_my_profile` — [app/routers/users.py:21](../../app/routers/users.py#L21).
- FunctionDef `update_my_profile` — [app/routers/users.py:25](../../app/routers/users.py#L25).
- FunctionDef `get_user_listings` — [app/routers/users.py:52](../../app/routers/users.py#L52).
- FunctionDef `get_public_profile` — [app/routers/users.py:72](../../app/routers/users.py#L72).
- FunctionDef `delete_avatar_file` — [app/routers/users.py:100](../../app/routers/users.py#L100).
- AsyncFunctionDef `upload_avatar` — [app/routers/users.py:110](../../app/routers/users.py#L110).
- FunctionDef `remove_avatar` — [app/routers/users.py:141](../../app/routers/users.py#L141).
## `app/routers/vehicles.py`

Строк: 100; SHA-256: `29107fbdb4bb8f77bc8faa7f94051e2791eeafaf04e15adc29609eb860df3f5d`.

- FunctionDef `get_vehicles` — [app/routers/vehicles.py:15](../../app/routers/vehicles.py#L15).
## `app/schemas/__init__.py`

Строк: 0; SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## `app/schemas/account.py`

Строк: 25; SHA-256: `d97f871fb8fb082246aefcd8b7ea766348d73790e603799816e6e8408c7f4779`.

- ClassDef `EmailLanguage` — [app/schemas/account.py:5](../../app/schemas/account.py#L5).
- ClassDef `PasswordResetEmail` — [app/schemas/account.py:10](../../app/schemas/account.py#L10).
- ClassDef `AccountToken` — [app/schemas/account.py:14](../../app/schemas/account.py#L14).
- ClassDef `PasswordReset` — [app/schemas/account.py:19](../../app/schemas/account.py#L19).
- ClassDef `AccountAction` — [app/schemas/account.py:23](../../app/schemas/account.py#L23).
## `app/schemas/admin.py`

Строк: 20; SHA-256: `df241352ab85ac63a1e1359b084361849ba642eb322ca0a68ce374f975f9151c`.

- ClassDef `UserStatusUpdate` — [app/schemas/admin.py:3](../../app/schemas/admin.py#L3).
- ClassDef `CategoryStatisticsResponse` — [app/schemas/admin.py:6](../../app/schemas/admin.py#L6).
- ClassDef `AdminStatisticsResponse` — [app/schemas/admin.py:12](../../app/schemas/admin.py#L12).
## `app/schemas/assistant.py`

Строк: 26; SHA-256: `93452a0c56ec573589143a4d9db30eac812e34d9add3f123abbf941caf4ca911`.

- ClassDef `ChatMessage` — [app/schemas/assistant.py:6](../../app/schemas/assistant.py#L6).
- ClassDef `AssistantRequest` — [app/schemas/assistant.py:12](../../app/schemas/assistant.py#L12).
- ClassDef `AssistantResponse` — [app/schemas/assistant.py:20](../../app/schemas/assistant.py#L20).
- ClassDef `AssistantStatus` — [app/schemas/assistant.py:25](../../app/schemas/assistant.py#L25).
## `app/schemas/category.py`

Строк: 24; SHA-256: `77da1bd59654c456eaa2b6a2fa8bdd18c06c7b3244643b17a8c34d1a167c3560`.

- ClassDef `CategoryCreate` — [app/schemas/category.py:4](../../app/schemas/category.py#L4).
- ClassDef `CategoryResponse` — [app/schemas/category.py:8](../../app/schemas/category.py#L8).
- ClassDef `SubcategoryCreate` — [app/schemas/category.py:12](../../app/schemas/category.py#L12).
- ClassDef `SubcategoryResponse` — [app/schemas/category.py:16](../../app/schemas/category.py#L16).
- ClassDef `CategoryUpdate` — [app/schemas/category.py:20](../../app/schemas/category.py#L20).
- ClassDef `SubcategoryUpdate` — [app/schemas/category.py:23](../../app/schemas/category.py#L23).
## `app/schemas/favorite.py`

Строк: 12; SHA-256: `eb63525cb7d2d2cff8fdf17714956325b5075d6ddb86aece284de681c16844ec`.

- ClassDef `FavoriteCreate` — [app/schemas/favorite.py:5](../../app/schemas/favorite.py#L5).
- ClassDef `FavoriteResponse` — [app/schemas/favorite.py:8](../../app/schemas/favorite.py#L8).
## `app/schemas/listing.py`

Строк: 96; SHA-256: `1cf50bdf74677349882f726967fe91519f406402a6f54c319115632f230de4b1`.

- ClassDef `ListingPreferenceCreate` — [app/schemas/listing.py:11](../../app/schemas/listing.py#L11).
- ClassDef `ListingPreferenceResponse` — [app/schemas/listing.py:16](../../app/schemas/listing.py#L16).
- ClassDef `ListingImageResponse` — [app/schemas/listing.py:20](../../app/schemas/listing.py#L20).
- ClassDef `ListingCreate` — [app/schemas/listing.py:25](../../app/schemas/listing.py#L25).
- ClassDef `ListingSummary` — [app/schemas/listing.py:44](../../app/schemas/listing.py#L44).
- ClassDef `ListingResponse` — [app/schemas/listing.py:58](../../app/schemas/listing.py#L58).
- ClassDef `MatchResponse` — [app/schemas/listing.py:65](../../app/schemas/listing.py#L65).
- ClassDef `ListingUpdate` — [app/schemas/listing.py:71](../../app/schemas/listing.py#L71).
- ClassDef `ListingPreferencesUpdate` — [app/schemas/listing.py:86](../../app/schemas/listing.py#L86).
- ClassDef `ListingStatusUpdate` — [app/schemas/listing.py:89](../../app/schemas/listing.py#L89).
- ClassDef `ListingPageResponse` — [app/schemas/listing.py:92](../../app/schemas/listing.py#L92).
- FunctionDef `validate_details` — [app/schemas/listing.py:38](../../app/schemas/listing.py#L38).
- FunctionDef `validate_required_fields` — [app/schemas/listing.py:80](../../app/schemas/listing.py#L80).
## `app/schemas/message.py`

Строк: 29; SHA-256: `467e514cdc36e22908a094311a0aeb2455727d7e7edc4714b99260b13a87fc4b`.

- ClassDef `MessageCreate` — [app/schemas/message.py:6](../../app/schemas/message.py#L6).
- ClassDef `MessageResponse` — [app/schemas/message.py:12](../../app/schemas/message.py#L12).
- ClassDef `MessageRead` — [app/schemas/message.py:22](../../app/schemas/message.py#L22).
- ClassDef `UnreadMessages` — [app/schemas/message.py:27](../../app/schemas/message.py#L27).
## `app/schemas/notification.py`

Строк: 14; SHA-256: `e50bba007ac4b413c28be56f32872de94757dde37b696461b6538a8903d8ee3f`.

- ClassDef `NotificationResponse` — [app/schemas/notification.py:4](../../app/schemas/notification.py#L4).
- ClassDef `UnreadCountResponse` — [app/schemas/notification.py:13](../../app/schemas/notification.py#L13).
## `app/schemas/product.py`

Строк: 12; SHA-256: `4a4b70c94a44e0d3768a34cd22188e1eb111ec894821f427d9984a35615cc9ab`.

- ClassDef `ProductDetailCreate` — [app/schemas/product.py:3](../../app/schemas/product.py#L3).
- ClassDef `ProductDetailResponse` — [app/schemas/product.py:7](../../app/schemas/product.py#L7).
- ClassDef `ProductDetailUpdate` — [app/schemas/product.py:11](../../app/schemas/product.py#L11).
## `app/schemas/property.py`

Строк: 29; SHA-256: `5eb326bb7b5f7bc4b37cd3308201aa554c7af40e154b1b7f0bac7b66494eccd6`.

- ClassDef `PropertyDetailCreate` — [app/schemas/property.py:4](../../app/schemas/property.py#L4).
- ClassDef `PropertyDetailResponse` — [app/schemas/property.py:18](../../app/schemas/property.py#L18).
- ClassDef `PropertyDetailUpdate` — [app/schemas/property.py:22](../../app/schemas/property.py#L22).
- FunctionDef `validate_floors` — [app/schemas/property.py:13](../../app/schemas/property.py#L13).
- FunctionDef `validate_area` — [app/schemas/property.py:26](../../app/schemas/property.py#L26).
## `app/schemas/report.py`

Строк: 23; SHA-256: `40489420d155c068e05e240c2a4d56621413117b068a0f95e220cc31aa9dd3f0`.

- ClassDef `ReportCreate` — [app/schemas/report.py:5](../../app/schemas/report.py#L5).
- ClassDef `ReportDecision` — [app/schemas/report.py:9](../../app/schemas/report.py#L9).
- ClassDef `ReportResponse` — [app/schemas/report.py:14](../../app/schemas/report.py#L14).
## `app/schemas/review.py`

Строк: 32; SHA-256: `87e82ef2f19a59f90e7e49c9196e24ba3e0874202291347956e0c93f2cdf8eb7`.

- ClassDef `ReviewCreate` — [app/schemas/review.py:6](../../app/schemas/review.py#L6).
- ClassDef `ReviewResponse` — [app/schemas/review.py:17](../../app/schemas/review.py#L17).
- ClassDef `ReviewPage` — [app/schemas/review.py:27](../../app/schemas/review.py#L27).
- FunctionDef `empty_comment` — [app/schemas/review.py:13](../../app/schemas/review.py#L13).
## `app/schemas/trade.py`

Строк: 39; SHA-256: `3b383a9b9d6820957ce2f27db338f95487b8967043c93b9f6becd383c71dc772`.

- ClassDef `TradeCreate` — [app/schemas/trade.py:8](../../app/schemas/trade.py#L8).
- ClassDef `TradeResponse` — [app/schemas/trade.py:19](../../app/schemas/trade.py#L19).
- ClassDef `FairTradeResponse` — [app/schemas/trade.py:33](../../app/schemas/trade.py#L33).
- FunctionDef `validate_listings` — [app/schemas/trade.py:14](../../app/schemas/trade.py#L14).
## `app/schemas/user.py`

Строк: 40; SHA-256: `9b5544a838567881db1b2738b04731b2892a56af173f2e03c052116e3b8478a1`.

- ClassDef `UserCreate` — [app/schemas/user.py:5](../../app/schemas/user.py#L5).
- ClassDef `UserUpdate` — [app/schemas/user.py:10](../../app/schemas/user.py#L10).
- ClassDef `UserPublicResponse` — [app/schemas/user.py:21](../../app/schemas/user.py#L21).
- ClassDef `UserResponse` — [app/schemas/user.py:28](../../app/schemas/user.py#L28).
- ClassDef `UserProfileResponse` — [app/schemas/user.py:34](../../app/schemas/user.py#L34).
- ClassDef `Token` — [app/schemas/user.py:38](../../app/schemas/user.py#L38).
- FunctionDef `validate_required_fields` — [app/schemas/user.py:15](../../app/schemas/user.py#L15).
## `app/schemas/vehicle.py`

Строк: 27; SHA-256: `8db285798c8dba57d9dea20e9054f6d5d9e6aad5e73dc68bcc95a89223837f2a`.

- ClassDef `VehicleDetailCreate` — [app/schemas/vehicle.py:5](../../app/schemas/vehicle.py#L5).
- ClassDef `VehicleDetailResponse` — [app/schemas/vehicle.py:22](../../app/schemas/vehicle.py#L22).
- ClassDef `VehicleDetailUpdate` — [app/schemas/vehicle.py:26](../../app/schemas/vehicle.py#L26).
- FunctionDef `validate_year` — [app/schemas/vehicle.py:17](../../app/schemas/vehicle.py#L17).
## `app/services/__init__.py`

Строк: 0; SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## `app/services/account_email.py`

Строк: 65; SHA-256: `b0cc49fc187954ef711fcc2baac1ba741110a9c5da1cd7fe98c2ad8d85a8624d`.

- FunctionDef `check_delivery` — [app/services/account_email.py:15](../../app/services/account_email.py#L15).
- FunctionDef `send_account_email` — [app/services/account_email.py:23](../../app/services/account_email.py#L23).
- FunctionDef `deliver_account_email` — [app/services/account_email.py:59](../../app/services/account_email.py#L59).
## `app/services/account_tokens.py`

Строк: 89; SHA-256: `d8f4680025427a5170a6405a84477260253e705fd6ad24326fed521fa4507b70`.

- FunctionDef `token_hash` — [app/services/account_tokens.py:17](../../app/services/account_tokens.py#L17).
- FunctionDef `limit_account_action` — [app/services/account_tokens.py:21](../../app/services/account_tokens.py#L21).
- FunctionDef `issue_token` — [app/services/account_tokens.py:42](../../app/services/account_tokens.py#L42).
- FunctionDef `reset_recipient` — [app/services/account_tokens.py:61](../../app/services/account_tokens.py#L61).
- FunctionDef `consume_token` — [app/services/account_tokens.py:67](../../app/services/account_tokens.py#L67).
## `app/services/assistant.py`

Строк: 245; SHA-256: `0aa3a66be9867c38dfababbb0827b17c38f6065cfbce32a3f212ab408de10264`.

- FunctionDef `configured` — [app/services/assistant.py:28](../../app/services/assistant.py#L28).
- FunctionDef `chat_slot` — [app/services/assistant.py:33](../../app/services/assistant.py#L33).
- ClassDef `ToolInput` — [app/services/assistant.py:53](../../app/services/assistant.py#L53).
- ClassDef `SearchInput` — [app/services/assistant.py:57](../../app/services/assistant.py#L57).
- ClassDef `ListingInput` — [app/services/assistant.py:72](../../app/services/assistant.py#L72).
- ClassDef `CompareInput` — [app/services/assistant.py:76](../../app/services/assistant.py#L76).
- ClassDef `ListingTools` — [app/services/assistant.py:98](../../app/services/assistant.py#L98).
- FunctionDef `groq_completion` — [app/services/assistant.py:170](../../app/services/assistant.py#L170).
- FunctionDef `answer_question` — [app/services/assistant.py:199](../../app/services/assistant.py#L199).
- FunctionDef `check_range` — [app/services/assistant.py:66](../../app/services/assistant.py#L66).
- FunctionDef `__init__` — [app/services/assistant.py:99](../../app/services/assistant.py#L99).
- FunctionDef `summary` — [app/services/assistant.py:103](../../app/services/assistant.py#L103).
- FunctionDef `accessible` — [app/services/assistant.py:110](../../app/services/assistant.py#L110).
- FunctionDef `execute` — [app/services/assistant.py:119](../../app/services/assistant.py#L119).
## `app/services/matching.py`

Строк: 104; SHA-256: `9c3502cfd7a9cf4d851c19410f9eefebc445e79fa6fdb20092450fa81788431c`.

- FunctionDef `matches_preferences` — [app/services/matching.py:7](../../app/services/matching.py#L7).
- FunctionDef `matches_condition` — [app/services/matching.py:19](../../app/services/matching.py#L19).
- FunctionDef `find_matches` — [app/services/matching.py:35](../../app/services/matching.py#L35).
## `app/services/notifications.py`

Строк: 18; SHA-256: `583376b5728647a08f033ee5256aefdf6a1db82fd804bf5433bf1788289077c6`.

- FunctionDef `create_notification` — [app/services/notifications.py:4](../../app/services/notifications.py#L4).
## `app/services/trading.py`

Строк: 199; SHA-256: `5e4a36e4149ef41ab4c9ad4a1c1b3be6d78da81c6468c0076c1c6f0fe855482d`.

- FunctionDef `create_trade` — [app/services/trading.py:10](../../app/services/trading.py#L10).
- FunctionDef `lock_trade_listings` — [app/services/trading.py:52](../../app/services/trading.py#L52).
- FunctionDef `process_trade` — [app/services/trading.py:66](../../app/services/trading.py#L66).
- FunctionDef `compare_values` — [app/services/trading.py:171](../../app/services/trading.py#L171).
## `app/services/uploads.py`

Строк: 74; SHA-256: `55cbf13022f493b5127137e91e8b62dc993d7bcb9c1867a85ee764ad9018776a`.

- AsyncFunctionDef `save_image` — [app/services/uploads.py:13](../../app/services/uploads.py#L13).
- AsyncFunctionDef `save_listing_image` — [app/services/uploads.py:70](../../app/services/uploads.py#L70).
- AsyncFunctionDef `save_avatar_image` — [app/services/uploads.py:73](../../app/services/uploads.py#L73).
## `app/static/account.css`

Строк: 11; SHA-256: `d3baa0d58c054262aa83e029dd2a7e9be606ccf7e6efbbbc0e4ca33aa021b881`.

## `app/static/account.js`

Строк: 141; SHA-256: `5e1fa53c24a4bb5c4bae70c5337123aa00a690781eb29cf6af7fbca08816b8e3`.

- function `errorMessage` — [app/static/account.js:40](../../app/static/account.js#L40).
- function `layout` — [app/static/account.js:46](../../app/static/account.js#L46).
- function `notice` — [app/static/account.js:49](../../app/static/account.js#L49).
- function `view` — [app/static/account.js:52](../../app/static/account.js#L52).
- function `afterRender` — [app/static/account.js:70](../../app/static/account.js#L70).
- function `verificationPanel` — [app/static/account.js:76](../../app/static/account.js#L76).
- function `refreshVerification` — [app/static/account.js:80](../../app/static/account.js#L80).
## `app/static/assistant.css`

Строк: 61; SHA-256: `fe4cec1a86086f8a3adcf467343a775bffbfb0966588651015b9a23d3cc2f5cc`.

## `app/static/assistant.js`

Строк: 181; SHA-256: `e02a54cec6b54908dcd5069154b3225f9dbc83a7b6fca4e1a65e61db073ca911`.

- function `close` — [app/static/assistant.js:47](../../app/static/assistant.js#L47).
- function `card` — [app/static/assistant.js:51](../../app/static/assistant.js#L51).
- function `render` — [app/static/assistant.js:66](../../app/static/assistant.js#L66).
- function `status` — [app/static/assistant.js:127](../../app/static/assistant.js#L127).
- function `submit` — [app/static/assistant.js:133](../../app/static/assistant.js#L133).
## `app/static/chat.css`

Строк: 20; SHA-256: `c2b37635f83192a9cfbf114c62554fd46fb4d560f95cc209cba024270c2213e8`.

## `app/static/chat.js`

Строк: 150; SHA-256: `fda2d55f519c528a562b20c64e9e9ec583ed39462d874229f7426c2814b18d96`.

- function `sync` — [app/static/chat.js:21](../../app/static/chat.js#L21).
- function `markup` — [app/static/chat.js:25](../../app/static/chat.js#L25).
- function `badges` — [app/static/chat.js:28](../../app/static/chat.js#L28).
- function `unread` — [app/static/chat.js:38](../../app/static/chat.js#L38).
- function `current` — [app/static/chat.js:44](../../app/static/chat.js#L44).
- function `draw` — [app/static/chat.js:45](../../app/static/chat.js#L45).
- function `markRead` — [app/static/chat.js:58](../../app/static/chat.js#L58).
- function `poll` — [app/static/chat.js:69](../../app/static/chat.js#L69).
- function `mount` — [app/static/chat.js:95](../../app/static/chat.js#L95).
## `app/static/i18n.js`

Строк: 13; SHA-256: `65b50b2a2ec71746bf03fadd0c9b6a3cd39430667356bd9eec2de7a747bab443`.

## `app/static/index.html`

Строк: 67; SHA-256: `4a6221c775a98b42ece889cb9b441eccf26b91728687b5fa0ef335432c03fd53`.

## `app/static/reports.js`

Строк: 6; SHA-256: `21989aac98866bba95303f895ce10472f0c1c7e174460122d8507f56f71b3947`.

## `app/static/reviews.css`

Строк: 28; SHA-256: `0417b5c7af9f75df8381754b33902d333f1b353e5ed539f3e471ad52abe5ba33`.

## `app/static/reviews.js`

Строк: 74; SHA-256: `3cdce1e40377df374ddd6090518ec3690a0ccf7148acf7d5f4fff935e26c4b68`.

- function `sync` — [app/static/reviews.js:21](../../app/static/reviews.js#L21).
- function `tradePanel` — [app/static/reviews.js:22](../../app/static/reviews.js#L22).
- function `profilePanel` — [app/static/reviews.js:23](../../app/static/reviews.js#L23).
- function `card` — [app/static/reviews.js:24](../../app/static/reviews.js#L24).
- function `form` — [app/static/reviews.js:25](../../app/static/reviews.js#L25).
- function `mount` — [app/static/reviews.js:29](../../app/static/reviews.js#L29).
## `app/static/style.css`

Строк: 1785; SHA-256: `adb3759323e1d9b03d9efddae972cc74c60569f0845536ac5ff6830d734e8988`.

## `app/static/workspace.css`

Строк: 594; SHA-256: `fc738673ebd8bc18d354a4b27ec38afd66f689957bdcb4fc5e8247d71183c639`.

## `app/static/workspace.js`

Строк: 677; SHA-256: `5da3263f8bbd6bd599f706274e6296f727aa2dbe356a43f68b97dbd3844ccf5c`.

- function `toast` — [app/static/workspace.js:33](../../app/static/workspace.js#L33).
- function `api` — [app/static/workspace.js:40](../../app/static/workspace.js#L40).
- function `errorText` — [app/static/workspace.js:55](../../app/static/workspace.js#L55).
- function `go` — [app/static/workspace.js:65](../../app/static/workspace.js#L65).
- function `route` — [app/static/workspace.js:71](../../app/static/workspace.js#L71).
- function `confirmAction` — [app/static/workspace.js:77](../../app/static/workspace.js#L77).
- function `toggleTheme` — [app/static/workspace.js:88](../../app/static/workspace.js#L88).
- function `themeControls` — [app/static/workspace.js:105](../../app/static/workspace.js#L105).
- function `shell` — [app/static/workspace.js:112](../../app/static/workspace.js#L112).
- function `heading` — [app/static/workspace.js:125](../../app/static/workspace.js#L125).
- function `empty` — [app/static/workspace.js:129](../../app/static/workspace.js#L129).
- function `accountLayout` — [app/static/workspace.js:133](../../app/static/workspace.js#L133).
- function `loginGate` — [app/static/workspace.js:139](../../app/static/workspace.js#L139).
- function `categoryTabs` — [app/static/workspace.js:144](../../app/static/workspace.js#L144).
- function `card` — [app/static/workspace.js:148](../../app/static/workspace.js#L148).
- function `pagination` — [app/static/workspace.js:154](../../app/static/workspace.js#L154).
- function `howSection` — [app/static/workspace.js:158](../../app/static/workspace.js#L158).
- function `homeView` — [app/static/workspace.js:162](../../app/static/workspace.js#L162).
- function `field` — [app/static/workspace.js:171](../../app/static/workspace.js#L171).
- function `selectField` — [app/static/workspace.js:175](../../app/static/workspace.js#L175).
- function `catalogView` — [app/static/workspace.js:182](../../app/static/workspace.js#L182).
- function `getListing` — [app/static/workspace.js:195](../../app/static/workspace.js#L195).
- function `listingView` — [app/static/workspace.js:201](../../app/static/workspace.js#L201).
- function `authView` — [app/static/workspace.js:215](../../app/static/workspace.js#L215).
- function `dashboardView` — [app/static/workspace.js:219](../../app/static/workspace.js#L219).
- function `myListingsView` — [app/static/workspace.js:224](../../app/static/workspace.js#L224).
- function `tabs` — [app/static/workspace.js:230](../../app/static/workspace.js#L230).
- function `favoritesView` — [app/static/workspace.js:234](../../app/static/workspace.js#L234).
- function `profileView` — [app/static/workspace.js:243](../../app/static/workspace.js#L243).
- function `settingsView` — [app/static/workspace.js:248](../../app/static/workspace.js#L248).
- function `preferenceRow` — [app/static/workspace.js:252](../../app/static/workspace.js#L252).
- function `readPreferences` — [app/static/workspace.js:258](../../app/static/workspace.js#L258).
- function `editorDetails` — [app/static/workspace.js:268](../../app/static/workspace.js#L268).
- function `editorView` — [app/static/workspace.js:281](../../app/static/workspace.js#L281).
- function `refreshEditorCategory` — [app/static/workspace.js:294](../../app/static/workspace.js#L294).
- function `submitListing` — [app/static/workspace.js:303](../../app/static/workspace.js#L303).
- function `tradeItems` — [app/static/workspace.js:332](../../app/static/workspace.js#L332).
- function `tradeButtons` — [app/static/workspace.js:337](../../app/static/workspace.js#L337).
- function `tradesView` — [app/static/workspace.js:344](../../app/static/workspace.js#L344).
- function `miniItem` — [app/static/workspace.js:357](../../app/static/workspace.js#L357).
- function `tradeView` — [app/static/workspace.js:361](../../app/static/workspace.js#L361).
- function `comparisonPanel` — [app/static/workspace.js:368](../../app/static/workspace.js#L368).
- function `offerView` — [app/static/workspace.js:372](../../app/static/workspace.js#L372).
- function `notificationsView` — [app/static/workspace.js:383](../../app/static/workspace.js#L383).
- function `matchesView` — [app/static/workspace.js:389](../../app/static/workspace.js#L389).
- function `table` — [app/static/workspace.js:397](../../app/static/workspace.js#L397).
- function `adminView` — [app/static/workspace.js:401](../../app/static/workspace.js#L401).
- function `refreshCategories` — [app/static/workspace.js:430](../../app/static/workspace.js#L430).
- function `categoryDialog` — [app/static/workspace.js:434](../../app/static/workspace.js#L434).
- function `updateUnread` — [app/static/workspace.js:445](../../app/static/workspace.js#L445).
- function `protectedView` — [app/static/workspace.js:451](../../app/static/workspace.js#L451).
- function `render` — [app/static/workspace.js:453](../../app/static/workspace.js#L453).
- function `changeLanguage` — [app/static/workspace.js:504](../../app/static/workspace.js#L504).
- function `renderNewPhotos` — [app/static/workspace.js:530](../../app/static/workspace.js#L530).
- function `toggleSaved` — [app/static/workspace.js:537](../../app/static/workspace.js#L537).
- function `initialize` — [app/static/workspace.js:667](../../app/static/workspace.js#L667).
## `tests/check_frontend.py`

Строк: 3; SHA-256: `1f94c8eb2d56adebe5b26f33b8cc9161b8d9c14162b692b6085298f5d555a2fe`.

## `tests/check_full_frontend.py`

Строк: 459; SHA-256: `ccb06cfb2d13820ec6c4f5a733a65d8954b7a4c1fa31be8f7bbbeeab6fecc65b`.

- ClassDef `MockAPI` — [tests/check_full_frontend.py:25](../../tests/check_full_frontend.py#L25).
- FunctionDef `ready` — [tests/check_full_frontend.py:228](../../tests/check_full_frontend.py#L228).
- FunctionDef `visit` — [tests/check_full_frontend.py:233](../../tests/check_full_frontend.py#L233).
- FunctionDef `__init__` — [tests/check_full_frontend.py:26](../../tests/check_full_frontend.py#L26).
- FunctionDef `respond` — [tests/check_full_frontend.py:48](../../tests/check_full_frontend.py#L48).
- FunctionDef `handle` — [tests/check_full_frontend.py:70](../../tests/check_full_frontend.py#L70).
- FunctionDef `page` — [tests/check_full_frontend.py:225](../../tests/check_full_frontend.py#L225).
## `tests/check_reports_frontend.py`

Строк: 41; SHA-256: `bcb5b4d88d4e2244a9e7fb3a16635493b4bbd165dc907bc998ba86eb0269ce95`.

## `tests/test_account.py`

Строк: 48; SHA-256: `8ffe3ecedcf25716101c827f1128976a35647c6a03ce3d86a74bd69e451a4112`.

- ClassDef `AccountEmailTests` — [tests/test_account.py:12](../../tests/test_account.py#L12).
- FunctionDef `test_local_mail_is_private_and_contains_a_fragment_link` — [tests/test_account.py:13](../../tests/test_account.py#L13).
- FunctionDef `test_smtp_uses_tls_and_delivery_errors_hide_secrets` — [tests/test_account.py:24](../../tests/test_account.py#L24).
- FunctionDef `test_email_request_cooldown_and_limit` — [tests/test_account.py:37](../../tests/test_account.py#L37).
## `tests/test_assistant.py`

Строк: 60; SHA-256: `8c483b0cb53cfeb5d73a4338e72a7b273641bbc10d3dbebef69123382d64ff5b`.

- ClassDef `AssistantProviderTests` — [tests/test_assistant.py:9](../../tests/test_assistant.py#L9).
- FunctionDef `test_provider_errors_are_sanitized` — [tests/test_assistant.py:10](../../tests/test_assistant.py#L10).
- FunctionDef `test_timeout_and_valid_provider_request` — [tests/test_assistant.py:23](../../tests/test_assistant.py#L23).
- FunctionDef `test_unavailable_model_has_specific_error` — [tests/test_assistant.py:39](../../tests/test_assistant.py#L39).
- FunctionDef `test_chat_limit_and_slot_release` — [tests/test_assistant.py:46](../../tests/test_assistant.py#L46).
- FunctionDef `timeout` — [tests/test_assistant.py:24](../../tests/test_assistant.py#L24).
- FunctionDef `success` — [tests/test_assistant.py:29](../../tests/test_assistant.py#L29).
## `tests/test_backend.py`

Строк: 662; SHA-256: `8498ee715be273a4722d62401be2ec4997e7f801f1d5b5c65a3993786ab2a797`.

- FunctionDef `public_snapshot` — [tests/test_backend.py:45](../../tests/test_backend.py#L45).
- ClassDef `BackendTests` — [tests/test_backend.py:63](../../tests/test_backend.py#L63).
- FunctionDef `setUpClass` — [tests/test_backend.py:65](../../tests/test_backend.py#L65).
- FunctionDef `cleanup_schema` — [tests/test_backend.py:89](../../tests/test_backend.py#L89).
- FunctionDef `setUp` — [tests/test_backend.py:100](../../tests/test_backend.py#L100).
- FunctionDef `request` — [tests/test_backend.py:146](../../tests/test_backend.py#L146).
- FunctionDef `make_listing` — [tests/test_backend.py:153](../../tests/test_backend.py#L153).
- FunctionDef `offer` — [tests/test_backend.py:167](../../tests/test_backend.py#L167).
- FunctionDef `test_private_trade_chat_permissions_and_unread` — [tests/test_backend.py:172](../../tests/test_backend.py#L172).
- FunctionDef `test_trade_chat_cursor_history_and_read_boundary` — [tests/test_backend.py:207](../../tests/test_backend.py#L207).
- FunctionDef `test_reviews_require_completed_exchange_and_participation` — [tests/test_backend.py:221](../../tests/test_backend.py#L221).
- FunctionDef `test_reviews_pagination_averages_and_blocked_accounts` — [tests/test_backend.py:257](../../tests/test_backend.py#L257).
- FunctionDef `test_listing_reports` — [tests/test_backend.py:277](../../tests/test_backend.py#L277).
- FunctionDef `test_auth_and_profiles` — [tests/test_backend.py:295](../../tests/test_backend.py#L295).
- FunctionDef `test_category_management` — [tests/test_backend.py:332](../../tests/test_backend.py#L332).
- FunctionDef `test_browsing_similar_and_moderation` — [tests/test_backend.py:349](../../tests/test_backend.py#L349).
- FunctionDef `test_trade_favorites_notifications_and_matching` — [tests/test_backend.py:387](../../tests/test_backend.py#L387).
- FunctionDef `test_uploads_and_file_cleanup` — [tests/test_backend.py:429](../../tests/test_backend.py#L429).
- FunctionDef `test_simultaneous_acceptance_and_confirmations` — [tests/test_backend.py:455](../../tests/test_backend.py#L455).
- FunctionDef `test_assistant_permissions_and_read_only_tools` — [tests/test_backend.py:520](../../tests/test_backend.py#L520).
- FunctionDef `test_assistant_chat_flow_and_configuration` — [tests/test_backend.py:549](../../tests/test_backend.py#L549).
- FunctionDef `test_email_verification_link_is_private_and_one_use` — [tests/test_backend.py:582](../../tests/test_backend.py#L582).
- FunctionDef `test_password_reset_changes_password_and_invalidates_sessions` — [tests/test_backend.py:601](../../tests/test_backend.py#L601).
- FunctionDef `test_account_links_expiry_resend_and_email_change` — [tests/test_backend.py:625](../../tests/test_backend.py#L625).
- FunctionDef `test_blocked_account_cannot_reset_or_verify` — [tests/test_backend.py:647](../../tests/test_backend.py#L647).
- FunctionDef `test_db` — [tests/test_backend.py:113](../../tests/test_backend.py#L113).
- FunctionDef `accept` — [tests/test_backend.py:473](../../tests/test_backend.py#L473).
- FunctionDef `confirm` — [tests/test_backend.py:499](../../tests/test_backend.py#L499).

## Реально установленные дистрибутивы

Это перечень окружения, а не доказательство использования каждого пакета приложением.

| Пакет | Установленная версия |
|---|---|
| alembic | 1.20.1 |
| annotated-doc | 0.0.7 |
| annotated-types | 0.8.0 |
| anyio | 4.16.0 |
| argon2-cffi | 25.1.0 |
| argon2-cffi-bindings | 26.2.0 |
| certifi | 2026.11.20 |
| cffi | 2.1.1 |
| click | 8.5.1 |
| dnspython | 2.9.2 |
| email-validator | 2.4.0 |
| fastapi | 0.165.0 |
| greenlet | 3.5.6 |
| h11 | 0.16.0 |
| httpcore | 1.0.9 |
| httptools | 0.9.0 |
| httpx | 0.28.1 |
| idna | 3.20 |
| Mako | 1.4.3 |
| MarkupSafe | 3.0.4 |
| opentelemetry-api | 1.45.2 |
| pillow | 13.0.0 |
| pip | 26.2.1 |
| playwright | 1.65.2 |
| psycopg | 3.3.9 |
| psycopg-binary | 3.3.9 |
| pwdlib | 0.4.2 |
| pycparser | 3.12 |
| pydantic | 2.14.4 |
| pydantic-settings | 2.16.3 |
| pydantic_core | 2.50.5 |
| PyJWT | 2.15.1 |
| python-dotenv | 1.2.4 |
| python-multipart | 0.0.34 |
| PyYAML | 6.0.4 |
| SQLAlchemy | 2.1.9 |
| starlette | 1.10.0 |
| typing-inspection | 0.4.5 |
| typing_extensions | 4.16.0 |
| tzdata | 2026.6 |
| uvicorn | 0.54.0 |
| watchfiles | 1.3.0 |
| websockets | 17.4 |

## Граф зависимостей дистрибутивов

Условия extras/platform из Requires-Dist не означают, что все условные зависимости активны.

```json
[
  {
    "name": "alembic",
    "version": "1.20.1",
    "requires": [
      "SQLAlchemy>=2.0",
      "Mako",
      "typing-extensions>=4.12",
      "tomli; python_version < \"3.11\"",
      "tzdata; extra == \"tz\""
    ]
  },
  {
    "name": "annotated-doc",
    "version": "0.0.7",
    "requires": []
  },
  {
    "name": "annotated-types",
    "version": "0.8.0",
    "requires": []
  },
  {
    "name": "anyio",
    "version": "4.16.0",
    "requires": [
      "exceptiongroup>=1.0.2; python_version < \"3.11\"",
      "idna>=2.8",
      "typing_extensions>=4.16.0; python_version < \"3.15\"",
      "trio>=0.32.0; extra == \"trio\""
    ]
  },
  {
    "name": "argon2-cffi",
    "version": "25.1.0",
    "requires": [
      "argon2-cffi-bindings"
    ]
  },
  {
    "name": "argon2-cffi-bindings",
    "version": "26.2.0",
    "requires": [
      "cffi>=1.0.1; python_version < \"3.14\"",
      "cffi>=2; python_version >= \"3.14\" and python_version < \"3.15\"",
      "cffi>=2.1.1; python_version >= \"3.15\""
    ]
  },
  {
    "name": "certifi",
    "version": "2026.11.20",
    "requires": []
  },
  {
    "name": "cffi",
    "version": "2.1.1",
    "requires": [
      "pycparser; implementation_name != \"PyPy\""
    ]
  },
  {
    "name": "click",
    "version": "8.5.1",
    "requires": []
  },
  {
    "name": "dnspython",
    "version": "2.9.2",
    "requires": [
      "black>=26.5 ; extra == 'dev'",
      "coverage>=7.15 ; extra == 'dev'",
      "hypercorn>=0.18.0 ; extra == 'dev'",
      "pyright>=1.1.411 ; extra == 'dev'",
      "pytest>=9.1 ; extra == 'dev'",
      "pytest-cov>=7.1 ; extra == 'dev'",
      "quart-trio>=0.12.0 ; extra == 'dev'",
      "ruff>=0.16.0 ; extra == 'dev'",
      "sphinx>=9.1.0 ; python_full_version >= '3.12' and extra == 'dev'",
      "sphinx-rtd-theme>=3.1.0 ; python_full_version >= '3.12' and extra == 'dev'",
      "trustme>=1.2.1 ; extra == 'dev'",
      "ty>=0.0.85 ; extra == 'dev'",
      "cryptography>=50 ; extra == 'dnssec'",
      "httpcore2>=2.13 ; extra == 'doh'",
      "httpx2>=2.13 ; extra == 'doh'",
      "h2>=4.4 ; extra == 'doh'",
      "aioquic>=1.3.0 ; extra == 'doq'",
      "idna>=3.20 ; extra == 'idna'",
      "trio>=0.34 ; extra == 'trio'",
      "wmi>=1.5.1 ; sys_platform == 'win32' and extra == 'wmi'"
    ]
  },
  {
    "name": "email-validator",
    "version": "2.4.0",
    "requires": [
      "dnspython>=2.0.0",
      "idna>=2.0.0"
    ]
  },
  {
    "name": "fastapi",
    "version": "0.165.0",
    "requires": [
      "starlette>=1.6.0",
      "anyio>=4.1.0",
      "pydantic>=2.9.0",
      "typing-extensions>=4.8.0",
      "typing-inspection>=0.4.2",
      "annotated-doc>=0.0.2",
      "opentelemetry-api>=1.44.0",
      "opentelemetry-sdk>=1.44.0; extra == \"opentelemetry\"",
      "opentelemetry-exporter-otlp-proto-http>=1.44.0; extra == \"opentelemetry\"",
      "opentelemetry-sdk>=1.44.0; extra == \"standard\"",
      "opentelemetry-exporter-otlp-proto-http>=1.44.0; extra == \"standard\"",
      "fastapi-cli[standard]>=0.0.32; extra == \"standard\"",
      "fastar>=0.9.0; extra == \"standard\"",
      "httpx<1.0.0,>=0.23.0; extra == \"standard\"",
      "httpx2>=2.0.0; extra == \"standard\"",
      "jinja2>=3.1.5; extra == \"standard\"",
      "python-multipart>=0.0.18; extra == \"standard\"",
      "email-validator>=2.0.0; extra == \"standard\"",
      "uvicorn[standard]>=0.12.0; extra == \"standard\"",
      "pydantic-settings>=2.0.0; extra == \"standard\"",
      "pydantic-extra-types>=2.0.0; extra == \"standard\"",
      "opentelemetry-sdk>=1.44.0; extra == \"standard-no-fastapi-cloud-cli\"",
      "opentelemetry-exporter-otlp-proto-http>=1.44.0; extra == \"standard-no-fastapi-cloud-cli\"",
      "fastapi-cli[standard-no-fastapi-cloud-cli]>=0.0.32; extra == \"standard-no-fastapi-cloud-cli\"",
      "httpx<1.0.0,>=0.23.0; extra == \"standard-no-fastapi-cloud-cli\"",
      "httpx2>=2.0.0; extra == \"standard-no-fastapi-cloud-cli\"",
      "jinja2>=3.1.5; extra == \"standard-no-fastapi-cloud-cli\"",
      "python-multipart>=0.0.18; extra == \"standard-no-fastapi-cloud-cli\"",
      "email-validator>=2.0.0; extra == \"standard-no-fastapi-cloud-cli\"",
      "uvicorn[standard]>=0.12.0; extra == \"standard-no-fastapi-cloud-cli\"",
      "pydantic-settings>=2.0.0; extra == \"standard-no-fastapi-cloud-cli\"",
      "pydantic-extra-types>=2.0.0; extra == \"standard-no-fastapi-cloud-cli\"",
      "opentelemetry-sdk>=1.44.0; extra == \"all\"",
      "opentelemetry-exporter-otlp-proto-http>=1.44.0; extra == \"all\"",
      "fastapi-cli[standard]>=0.0.32; extra == \"all\"",
      "httpx<1.0.0,>=0.23.0; extra == \"all\"",
      "httpx2>=2.0.0; extra == \"all\"",
      "jinja2>=3.1.5; extra == \"all\"",
      "python-multipart>=0.0.18; extra == \"all\"",
      "itsdangerous>=1.1.0; extra == \"all\"",
      "pyyaml>=5.3.1; extra == \"all\"",
      "email-validator>=2.0.0; extra == \"all\"",
      "uvicorn[standard]>=0.12.0; extra == \"all\"",
      "pydantic-settings>=2.0.0; extra == \"all\"",
      "pydantic-extra-types>=2.0.0; extra == \"all\""
    ]
  },
  {
    "name": "greenlet",
    "version": "3.5.6",
    "requires": [
      "Sphinx; extra == \"docs\"",
      "furo; extra == \"docs\"",
      "objgraph; extra == \"test\"",
      "psutil; extra == \"test\"",
      "setuptools; extra == \"test\""
    ]
  },
  {
    "name": "h11",
    "version": "0.16.0",
    "requires": []
  },
  {
    "name": "httpcore",
    "version": "1.0.9",
    "requires": [
      "certifi",
      "h11>=0.16",
      "anyio<5.0,>=4.0; extra == 'asyncio'",
      "h2<5,>=3; extra == 'http2'",
      "socksio==1.*; extra == 'socks'",
      "trio<1.0,>=0.22.0; extra == 'trio'"
    ]
  },
  {
    "name": "httptools",
    "version": "0.9.0",
    "requires": []
  },
  {
    "name": "httpx",
    "version": "0.28.1",
    "requires": [
      "anyio",
      "certifi",
      "httpcore==1.*",
      "idna",
      "brotli; (platform_python_implementation == 'CPython') and extra == 'brotli'",
      "brotlicffi; (platform_python_implementation != 'CPython') and extra == 'brotli'",
      "click==8.*; extra == 'cli'",
      "pygments==2.*; extra == 'cli'",
      "rich<14,>=10; extra == 'cli'",
      "h2<5,>=3; extra == 'http2'",
      "socksio==1.*; extra == 'socks'",
      "zstandard>=0.18.0; extra == 'zstd'"
    ]
  },
  {
    "name": "idna",
    "version": "3.20",
    "requires": [
      "ruff >= 0.16.0 ; extra == \"all\"",
      "mypy >= 1.11.2 ; extra == \"all\"",
      "ty >= 0.0.37 ; extra == \"all\"",
      "pytest >= 8.3.2 ; extra == \"all\"",
      "hypothesis >= 6.141.1 ; extra == \"all\"",
      "coverage >= 7.10.0 ; extra == \"all\""
    ]
  },
  {
    "name": "Mako",
    "version": "1.4.3",
    "requires": [
      "MarkupSafe>=2.0",
      "pytest; extra == \"testing\"",
      "Babel; extra == \"babel\"",
      "lingua>=4.16; extra == \"lingua\""
    ]
  },
  {
    "name": "MarkupSafe",
    "version": "3.0.4",
    "requires": []
  },
  {
    "name": "opentelemetry-api",
    "version": "1.45.2",
    "requires": [
      "typing-extensions>=4.5.0"
    ]
  },
  {
    "name": "pillow",
    "version": "13.0.0",
    "requires": [
      "furo; extra == \"docs\"",
      "olefile; extra == \"docs\"",
      "sphinx>=8.2; extra == \"docs\"",
      "sphinx-autobuild; extra == \"docs\"",
      "sphinx-copybutton; extra == \"docs\"",
      "sphinx-inline-tabs; extra == \"docs\"",
      "sphinxext-opengraph; extra == \"docs\"",
      "olefile; extra == \"fpx\"",
      "olefile; extra == \"mic\"",
      "arro3-compute; extra == \"test-arrow\"",
      "arro3-core; extra == \"test-arrow\"",
      "nanoarrow; extra == \"test-arrow\"",
      "pyarrow; extra == \"test-arrow\"",
      "coverage>=7.4.2; extra == \"tests\"",
      "defusedxml; extra == \"tests\"",
      "markdown2; extra == \"tests\"",
      "olefile; extra == \"tests\"",
      "packaging; extra == \"tests\"",
      "psutil; (sys_platform == \"linux\" or sys_platform == \"darwin\") and extra == \"tests\"",
      "pytest; extra == \"tests\"",
      "pytest-cov; extra == \"tests\"",
      "pytest-timeout; extra == \"tests\"",
      "pytest-xdist; extra == \"tests\"",
      "setuptools; extra == \"tests\"",
      "trove-classifiers>=2024.10.12; extra == \"tests\"",
      "defusedxml; extra == \"xmp\""
    ]
  },
  {
    "name": "pip",
    "version": "26.2.1",
    "requires": []
  },
  {
    "name": "playwright",
    "version": "1.65.2",
    "requires": [
      "greenlet<4.0.0,>=3.1.1"
    ]
  },
  {
    "name": "psycopg",
    "version": "3.3.9",
    "requires": [
      "typing-extensions>=4.6; python_version < \"3.13\"",
      "tzdata; sys_platform == \"win32\"",
      "psycopg-c==3.3.9; implementation_name != \"pypy\" and extra == \"c\"",
      "psycopg-binary==3.3.9; implementation_name != \"pypy\" and extra == \"binary\"",
      "psycopg-pool; extra == \"pool\"",
      "anyio>=4.0; extra == \"test\"",
      "mypy>=2.1.0; implementation_name != \"pypy\" and extra == \"test\"",
      "pproxy>=2.7; extra == \"test\"",
      "pytest>=6.2.5; extra == \"test\"",
      "pytest-cov>=3.0; extra == \"test\"",
      "pytest-randomly>=3.5; extra == \"test\"",
      "ast-comments>=1.1.2; extra == \"dev\"",
      "black>=26.1.0; extra == \"dev\"",
      "codespell>=2.2; extra == \"dev\"",
      "cython-lint>=0.21; extra == \"dev\"",
      "dnspython>=2.1; extra == \"dev\"",
      "flake8>=4.0; extra == \"dev\"",
      "isort[colors]>=6.0; extra == \"dev\"",
      "isort-psycopg>=0.0.3; extra == \"dev\"",
      "mypy>=2.1.0; extra == \"dev\"",
      "pre-commit>=4.0.1; extra == \"dev\"",
      "types-setuptools>=57.4; extra == \"dev\"",
      "types-shapely>=2.0; extra == \"dev\"",
      "wheel>=0.37; extra == \"dev\"",
      "Sphinx>=9.1; extra == \"docs\"",
      "furo==2025.12.19; extra == \"docs\"",
      "sphinx-autobuild>=2025.8.25; extra == \"docs\"",
      "sphinx-autodoc-typehints>=3.10.2; extra == \"docs\""
    ]
  },
  {
    "name": "psycopg-binary",
    "version": "3.3.9",
    "requires": []
  },
  {
    "name": "pwdlib",
    "version": "0.4.2",
    "requires": [
      "argon2-cffi>=23.1.0; extra == 'argon2'",
      "bcrypt>=4.1.2; extra == 'bcrypt'"
    ]
  },
  {
    "name": "pycparser",
    "version": "3.12",
    "requires": []
  },
  {
    "name": "pydantic",
    "version": "2.14.4",
    "requires": [
      "annotated-types>=0.6.0",
      "pydantic-core==2.50.5",
      "typing-extensions>=4.16.0",
      "typing-inspection>=0.4.4",
      "email-validator>=2.0.0; extra == 'email'",
      "tzdata; (platform_system == 'Windows') and extra == 'timezone'"
    ]
  },
  {
    "name": "pydantic-settings",
    "version": "2.16.3",
    "requires": [
      "pydantic>=2.7.0",
      "python-dotenv>=1.2.2",
      "typing-extensions>=4.0.0",
      "typing-inspection>=0.4.0",
      "boto3>=1.35.0; extra == 'aws-secrets-manager'",
      "boto3>=1.35.0; extra == 'aws-systems-manager'",
      "azure-identity>=1.16.0; extra == 'azure-key-vault'",
      "azure-keyvault-secrets>=4.8.0; extra == 'azure-key-vault'",
      "google-cloud-secret-manager>=2.23.1; extra == 'gcp-secret-manager'",
      "pyyaml>=6.0.1; extra == 'yaml'"
    ]
  },
  {
    "name": "pydantic_core",
    "version": "2.50.5",
    "requires": [
      "typing-extensions>=4.16.0"
    ]
  },
  {
    "name": "PyJWT",
    "version": "2.15.1",
    "requires": [
      "typing_extensions>=4.0; python_version < \"3.11\"",
      "cryptography>=3.4.0; extra == \"crypto\""
    ]
  },
  {
    "name": "python-dotenv",
    "version": "1.2.4",
    "requires": [
      "click>=5.0; extra == \"cli\""
    ]
  },
  {
    "name": "python-multipart",
    "version": "0.0.34",
    "requires": []
  },
  {
    "name": "PyYAML",
    "version": "6.0.4",
    "requires": []
  },
  {
    "name": "SQLAlchemy",
    "version": "2.1.9",
    "requires": [
      "typing-extensions>=4.6.0",
      "greenlet>=1; extra == \"asyncio\"",
      "mypy>=2.4; extra == \"mypy\"",
      "types-greenlet>=2; extra == \"mypy\"",
      "pyodbc; extra == \"mssql\"",
      "pymssql; extra == \"mssql-pymssql\"",
      "pyodbc; extra == \"mssql-pyodbc\"",
      "mssql-python>=1.9.0; extra == \"mssql-python\"",
      "mysqlclient>=1.4.0; extra == \"mysql\"",
      "mysql-connector-python; extra == \"mysql-connector\"",
      "mariadb!=1.1.10,!=1.1.2,!=1.1.5,>=1.0.1; extra == \"mariadb-connector\"",
      "oracledb>=2.0.1; extra == \"oracle\"",
      "cx_oracle>=8; extra == \"oracle-cxoracle\"",
      "oracledb>=2.0.1; extra == \"oracle-oracledb\"",
      "psycopg!=3.1.15,>=3.0.7; extra == \"postgresql\"",
      "pg8000>=1.29.3; extra == \"postgresql-pg8000\"",
      "sqlalchemy[asyncio]; extra == \"postgresql-asyncpg\"",
      "asyncpg; extra == \"postgresql-asyncpg\"",
      "psycopg2-binary; extra == \"postgresql-psycopg2binary\"",
      "psycopg2cffi; extra == \"postgresql-psycopg2cffi\"",
      "psycopg!=3.1.15,>=3.0.7; extra == \"postgresql-psycopg\"",
      "psycopg[binary]!=3.1.15,>=3.0.7; extra == \"postgresql-psycopgbinary\"",
      "pymysql; extra == \"pymysql\"",
      "cymysql; extra == \"cymysql\"",
      "sqlalchemy[asyncio]; extra == \"aiomysql\"",
      "aiomysql; extra == \"aiomysql\"",
      "sqlalchemy[asyncio]; extra == \"aioodbc\"",
      "aioodbc; extra == \"aioodbc\"",
      "sqlalchemy[asyncio]; extra == \"asyncmy\"",
      "asyncmy>=0.2.12; extra == \"asyncmy\"",
      "sqlalchemy[asyncio]; extra == \"aiosqlite\"",
      "aiosqlite; extra == \"aiosqlite\"",
      "sqlcipher3_binary; extra == \"sqlcipher\""
    ]
  },
  {
    "name": "starlette",
    "version": "1.10.0",
    "requires": [
      "anyio<5,>=4.0.0",
      "typing-extensions>=4.10.0; python_version < '3.13'",
      "httpx2>=2.0.0; extra == 'full'",
      "httpx<0.29.0,>=0.27.0; extra == 'full'",
      "itsdangerous; extra == 'full'",
      "jinja2; extra == 'full'",
      "opentelemetry-api; extra == 'full'",
      "python-multipart>=0.0.18; extra == 'full'",
      "pyyaml; extra == 'full'"
    ]
  },
  {
    "name": "typing-inspection",
    "version": "0.4.5",
    "requires": [
      "typing-extensions>=4.15.0"
    ]
  },
  {
    "name": "typing_extensions",
    "version": "4.16.0",
    "requires": []
  },
  {
    "name": "tzdata",
    "version": "2026.6",
    "requires": []
  },
  {
    "name": "uvicorn",
    "version": "0.54.0",
    "requires": [
      "click>=7.0",
      "h11>=0.8",
      "typing-extensions>=4.0; python_version < '3.11'",
      "httptools>=0.8.0; extra == 'standard'",
      "python-dotenv>=0.13; extra == 'standard'",
      "pyyaml>=5.1; extra == 'standard'",
      "uvloop>=0.15.1; (sys_platform != 'win32' and (sys_platform != 'cygwin' and platform_python_implementation != 'PyPy')) and extra == 'standard'",
      "watchfiles>=0.20; extra == 'standard'",
      "websockets>=13.0; extra == 'standard'"
    ]
  },
  {
    "name": "watchfiles",
    "version": "1.3.0",
    "requires": [
      "anyio>=3.0.0"
    ]
  },
  {
    "name": "websockets",
    "version": "17.4",
    "requires": []
  }
]
```
