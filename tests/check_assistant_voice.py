"""Browser voice UI and lifecycle tests. Fake speech hardware; no DB/API/audio writes."""
import json
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.path = '/static/index.html'
        super().do_GET()

    def log_message(self, *args):
        pass


SPEECH = r"""
window.voiceTest={recognitions:[],spoken:[],cancelled:0};
class Recognition {
 constructor(){voiceTest.recognitions.push(this);}
 start(){this.started=true;}
 stop(){this.stopped=true;this.onend?.();}
 abort(){this.aborted=true;this.onend?.();}
}
Object.defineProperty(window,'SpeechRecognition',{configurable:true,value:Recognition});
Object.defineProperty(window,'SpeechSynthesisUtterance',{configurable:true,value:class {constructor(text){this.text=text;}}});
Object.defineProperty(window,'speechSynthesis',{configurable:true,value:{
 getVoices:()=>[{name:'English test',lang:'en-US',localService:true},{name:'Russian test',lang:'ru-RU',localService:true}],
 speak:u=>voiceTest.spoken.push(u),cancel:()=>voiceTest.cancelled++
}});
sessionStorage.setItem('tradeloop-token','test-token');
localStorage.setItem('tradeloop-lang','en');
"""


def main():
    server = ThreadingHTTPServer(('127.0.0.1', 0), partial(Handler, directory=str(ROOT / 'app')))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    url = f'http://127.0.0.1:{server.server_port}'
    errors, requests = [], []

    def respond(route):
        request = route.request
        path = urlparse(request.url).path
        if path == '/' or path.startswith('/static/'):
            route.continue_(); return
        data = {'/auth/me': {'id': 1, 'username': 'voice_test', 'role': 'user', 'is_active': True},
                '/favorites': [], '/categories': [], '/subcategories': [],
                '/notifications/unread-count': {'unread_count': 0},
                '/listings': {'items': [], 'total': 0, 'limit': 6, 'offset': 0},
                '/assistant/status': {'configured': True}}
        if path == '/assistant/chat':
            requests.append(request.post_data_json)
            route.fulfill(json={'answer': 'A useful answer. ' * 30, 'listings': []}); return
        route.fulfill(json=data.get(path, {}))

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(channel='chrome', headless=True)
            context = browser.new_context(viewport={'width': 390, 'height': 850})
            context.add_init_script(SPEECH)
            context.route('**/*', respond)
            page = context.new_page()
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.goto(url, wait_until='domcontentloaded')
            page.locator('#assistant-launcher').click()
            page.wait_for_function("document.querySelector('#assistant-mic')?.disabled===false")
            page.locator('#assistant-input').fill('Existing draft')
            page.locator('#assistant-mic').click()
            assert page.locator('#assistant-mic').get_attribute('aria-pressed') == 'true'
            assert page.locator('#assistant-input').evaluate('(el)=>el.readOnly')
            assert page.locator('#assistant-form button[type=submit]').is_disabled()
            page.evaluate("voiceTest.recognitions.at(-1).onresult({results:[[{transcript:'find a laptop'}]]})")
            assert page.locator('#assistant-input').input_value() == 'Existing draft find a laptop'
            page.evaluate("voiceTest.recognitions.at(-1).onresult({results:[[{transcript:'find a MacBook'}]]})")
            assert page.locator('#assistant-input').input_value() == 'Existing draft find a MacBook'
            assert len(requests) == 0, 'Dictation must never auto-send'
            page.locator('#assistant-mic').click()
            assert page.locator('#assistant-input').evaluate('(el)=>!el.readOnly')
            page.locator('#assistant-form button[type=submit]').click()
            page.locator('[data-voice-read]').wait_for()
            assert len(requests) == 1 and 'MacBook' in requests[0]['message']
            assert page.evaluate('voiceTest.spoken.length') == 0, 'No unsolicited playback'
            page.locator('[data-voice-read]').click()
            assert page.evaluate('voiceTest.spoken.at(-1).lang') == 'en-US'
            page.evaluate('voiceTest.spoken.at(-1).onend()')
            assert page.evaluate('voiceTest.spoken.length') == 2, 'Long answers use chunks'
            page.locator('[data-voice-read]').click()
            assert page.locator('[data-voice-read]').get_attribute('aria-pressed') == 'false'
            assert page.locator('#assistant-voice-language option[value=tg]').count() == 0
            page.locator('#assistant-voice-language').select_option('ru')
            page.locator('[data-voice-read]').click()
            assert page.evaluate('voiceTest.spoken.at(-1).lang') == 'ru-RU'
            page.locator('#assistant-mic').click()
            assert page.evaluate('voiceTest.cancelled') > 0
            assert page.evaluate('voiceTest.recognitions.at(-1).lang') == 'ru-RU'
            page.evaluate("voiceTest.recognitions.at(-1).onerror({error:'not-allowed'})")
            assert page.locator('.ai-voice-status').inner_text() == page.evaluate("translate('avPermission')")
            page.locator('#assistant-mic').click()
            page.evaluate('()=>{window.staleVoiceResult=voiceTest.recognitions.at(-1).onresult;}')
            page.keyboard.press('Escape')
            assert page.evaluate('voiceTest.recognitions.at(-1).aborted')
            page.evaluate("staleVoiceResult({results:[[{transcript:'must be ignored'}]]})")
            page.locator('#assistant-launcher').click()
            assert 'must be ignored' not in page.locator('#assistant-input').input_value()
            page.locator('#assistant-input').fill('x' * 1995)
            page.locator('#assistant-mic').click()
            page.evaluate("voiceTest.recognitions.at(-1).onresult({results:[[{transcript:'a long new phrase'}]]})")
            assert len(page.locator('#assistant-input').input_value()) == 2000
            assert page.locator('#assistant-mic').get_attribute('aria-pressed') == 'false'
            # Language/theme rerenders and lifecycle cancellation in the real panel.
            for language in ('ru', 'tg', 'en'):
                page.locator('#language-select').select_option(language)
                page.wait_for_function('(lang)=>document.documentElement.lang===lang', arg=language)
                assert page.locator('#assistant-voice-language').input_value() == ('en' if language == 'en' else 'ru')
                for theme in ('dark', 'light'):
                    page.evaluate('(theme)=>document.documentElement.dataset.theme=theme', theme)
                    assert not page.evaluate('document.documentElement.scrollWidth>innerWidth')
                    panel = page.locator('#assistant-panel')
                    assert panel.bounding_box()['height'] > 0
            page.locator('#assistant-input').fill('')
            page.locator('#assistant-mic').click()
            page.evaluate('window.staleVoiceResult=voiceTest.recognitions.at(-1).onresult;window.tradeLoopAssistant.sync(null)')
            page.evaluate("staleVoiceResult({results:[[{transcript:'private old account'}]]})")
            assert page.locator('#assistant-input').count() == 0
            assert page.locator('.ai-message').count() == 0
            assert not errors, errors
            print('PASS: dictation, editable text, no auto-send, playback/chunks/stop, languages, denial, limit, account/close cleanup, mobile themes')
            # Unsupported browsers retain normal text chat.
            unsupported = browser.new_context()
            unsupported.add_init_script(SPEECH + "Object.defineProperty(window,'SpeechRecognition',{value:undefined});Object.defineProperty(window,'webkitSpeechRecognition',{value:undefined});Object.defineProperty(window,'speechSynthesis',{value:undefined});")
            unsupported.route('**/*', respond)
            tab = unsupported.new_page(); tab.goto(url, wait_until='domcontentloaded')
            tab.locator('#assistant-launcher').click()
            tab.wait_for_function("document.querySelector('#assistant-input')?.disabled===false")
            assert tab.locator('#assistant-mic').is_disabled()
            tab.locator('#assistant-input').fill('Still works without speech')
            tab.locator('#assistant-form button[type=submit]').click()
            tab.locator('.ai-message-assistant').wait_for()
            assert tab.locator('[data-voice-read]').is_disabled()
            print('PASS: browser without speech support retains text chat')
            browser.close()
    finally:
        server.shutdown();server.server_close();thread.join(timeout=5)


if __name__ == '__main__':
    main()
