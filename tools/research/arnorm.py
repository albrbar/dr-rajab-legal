"""Arabic normalization shared by index and search (OCR-tolerant)."""
import re
_DIAC = re.compile(r'[ؐ-ًؚ-ٰٟۖ-ۭـ]')  # tashkeel + tatweel
_MAP = str.maketrans({'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ئ':'ي','ؤ':'و','ة':'ه','ک':'ك','ی':'ي','۰':'0','٠':'0','١':'1','٢':'2','٣':'3','٤':'4','٥':'5','٦':'6','٧':'7','٨':'8','٩':'9'})
def norm(s: str) -> str:
    s = _DIAC.sub('', s or '').translate(_MAP).lower()
    return re.sub(r'\s+', ' ', s)
def arabic_ratio(s: str) -> float:
    letters = [c for c in s if c.isalpha()]
    return sum('؀' <= c <= 'ۿ' for c in letters) / len(letters) if letters else 0.0

_FWD = {'في','من','علي','الي','عن','التي','الذي','ان'}
_REV = {'يف','نم','يلع','يلا','نع','يتلا','يذلا','نا'}
def looks_reversed(s: str) -> bool:
    """Broken Arabic text layers often store words reversed (e.g. 'يف' for 'في')."""
    w = norm(s).split()
    f = sum(x in _FWD for x in w); r = sum(x in _REV for x in w)
    return r > f
