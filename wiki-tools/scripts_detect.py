"""Does a page contain ready-made wording (scripts, texts, emails, voicemails, forms, prompts)?

Such pages tell readers to use the master scripts instead. A false yes costs one extra
sentence; a false no leaves unreviewed wording unmarked, so this leans towards yes.
"""
import html
import re

NAME = re.compile(r'(?:^|[-/_])(?:scripts?|templates?|prompts?|prompting|sms|texts|emails?|e-mail|letters?|newsletters?|voicemail|'
                  r'repl(?:y|ies)|messages?|messaging|sequences?|captions?|snippets?|forms?|wording|swipe|microcopy|copy|copywriting)(?:$|[-/_.])')
HEAD = re.compile(r'\b(?:scripts?|templates?|prompts?(?! beat)|(?:simple|sample|exact) wording|copy[- ]paste|ready[- ]to[- ](?:use|send|print)|what to say|say this|'
                  r'voicemails?|sample (?:texts?|emails?|messages?|letters?|posts?|repl(?:y|ies))|(?:text|email|message|letter|reply|caption|form) \d)\b', re.I)
FILL = re.compile(r'\[(?!\d|x\]|MARKETING)[A-Za-z$][^\]\n]{0,60}\]|\{[A-Za-z$][^}\n]{0,60}\}')
SPEECH = re.compile(r'\b(?:you|your|we|we\'re|we\'ll|i|i\'m|i\'ll|us|our)\b', re.I)
QUOTE = re.compile(r'(?:^|(?<=[\s(:>]))[“"](?=\S)([^“”"]{45,900})(?<=\S)[”"](?=$|[\s).,;:])')
SUM = re.compile(r'(?:^|\s)=|_{4}|=[A-Z]+\(')
CODE = re.compile(r'^\s*(?:[{<#$]|curl |npm |pip |git |npx |import |def |const |select )', re.I)
FRONT = re.compile(r'^(?:hi|hey|hello|thanks|thank you|dear|good (?:morning|news)|sorry|just|quick|welcome|you\'ve reached|reminder)\b', re.I)


def _text(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()


def why(path, body, anecdote=False):
    """Reason string if the page has ready-made wording, else ''."""
    name = path.rsplit('/', 1)[-1]
    if NAME.search(name[:-3] if name.endswith('.md') else name):
        return 'name'
    if anecdote:            # quotes there are what people said, not wording to use
        return ''
    for h in re.findall(r'<h[2-6][^>]*>(.*?)</h[2-6]>', body, re.S):
        if HEAD.search(_text(h)):
            return 'heading'
    for b in re.findall(r'<blockquote>(.*?)</blockquote>', body, re.S):
        t = _text(b)
        if FILL.search(t) or FRONT.match(t.lstrip('"“')) or (t[:1] in '"“' and SPEECH.search(t)):
            return 'quote block'
    for b in re.findall(r'<pre>(.*?)</pre>', body, re.S):
        t = _text(b)
        if len(t) > 60 and not CODE.match(t) and SPEECH.search(t) and (FILL.search(t) or FRONT.match(t) or not SUM.search(t)):
            return 'text block'
    rest = re.sub(r'<pre>.*?</pre>|<blockquote>.*?</blockquote>', ' ', body, flags=re.S)
    for part in re.split(r'</?(?:p|li|td|th|tr|ul|ol|table|h\d|br)\b[^>]*>', rest):
        if '"' not in part and '&quot;' not in part and '“' not in part:
            continue
        for q in QUOTE.findall(_text(part)):
            if FILL.search(q) or FRONT.match(q) or (len(q) > 70 and re.search(r'\byour?\b', q, re.I)
                                                    and re.search(r"\b(?:we|we're|we'll|i|i'm|i'll|i'd|us|our)\b", q, re.I)):
                return 'quoted wording'
    return ''


def self_test():
    cases = [
        ('a/x.md', '<blockquote><p>"Hi [Name], it\'s [Salon]."</p></blockquote>', True),
        ('a/x.md', '<h2>Voicemail script</h2>', True),
        ('a/x.md', '<table><tr><td>"Thanks for calling. What breed is your dog, and what do you need today?"</td></tr></table>', True),
        ('a/x.md', '<pre><code>You are the front desk assistant for our salon. Ask about bites and health first.</code></pre>', True),
        ('a/scripts.md', '<p>Text.</p>', True),
        ('a/metrics.md', '<pre><code>Monthly gain = recovered visits x what you keep per groom + the extra price per groom</code></pre>', False),
        ('a/x.md', '<h2>Wording rules</h2><p>The "best" shop and the "nice" shop.</p>', False),
    ]
    return ['script detection wrong for %s' % b[:50] for p, b, want in cases if bool(why(p, b)) != want]
