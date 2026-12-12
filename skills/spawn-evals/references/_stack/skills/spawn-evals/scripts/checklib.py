"""Small deterministic helpers for per-skill objective check packages."""
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen


def word_count(text):
    return len(text.split())


def character_count(text):
    return len(text)


def protected_tokens(text, tokens):
    return all(isinstance(token, str) and token and token in text for token in tokens)


def _http_error(error):
    code = error.code
    status = 'fail' if code in {404, 410} or 400 <= code < 500 and code not in {401, 403, 408, 425, 429} else 'unverified'
    if 200 <= code < 400:
        status = 'pass'
    return {'status': status, 'status_code': code, 'final_url': error.geturl()}


def url_reachable(url, timeout=8):
    """Check URL reachability only; this does not validate the linked content."""
    parsed = urlparse(url)
    if parsed.scheme not in {'http', 'https'} or not parsed.netloc:
        return {'status': 'fail', 'detail': 'invalid-http-url'}
    headers = {'User-Agent': 'AgentStackObjectiveCheck/1.0'}
    try:
        request = Request(url, method='HEAD', headers=headers)
        with urlopen(request, timeout=timeout) as response:
            if 200 <= response.status < 400:
                return {'status': 'pass', 'status_code': response.status, 'final_url': response.geturl()}
            if response.status not in {403, 405, 501}:
                return {'status': 'fail' if 400 <= response.status < 500 and response.status not in {408, 425, 429} else 'unverified',
                        'status_code': response.status, 'final_url': response.geturl()}
    except HTTPError as error:
        if error.code not in {403, 405, 501}:
            return _http_error(error)
    except (URLError, TimeoutError, OSError):
        # A failed HEAD can reflect host restrictions. Retry with a small GET.
        pass
    try:
        request = Request(url, method='GET', headers={**headers, 'Range': 'bytes=0-0'})
        with urlopen(request, timeout=timeout) as response:
            return {'status': 'pass' if 200 <= response.status < 400 else 'fail',
                    'status_code': response.status, 'final_url': response.geturl()}
    except HTTPError as error:
        return _http_error(error)
    except (URLError, TimeoutError, OSError) as error:
        return {'status': 'unverified', 'detail': type(error).__name__}
