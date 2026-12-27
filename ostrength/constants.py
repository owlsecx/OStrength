

# ─── APP METADATA ────────────────────────────────────────────────────────────
APP_NAME  = "OStrength"
VERSION   = "v2.0.0"
DEV       = "khaled.s.haddad"
SITE      = "owlsec.org"
YEAR      = "2026"
TAGLINE   = "Professional Password Strength Analyzer"

# ─── COLOUR PALETTE ──────────────────────────────────────────────────────────
BG        = "#0d1117"
SB        = "#161b22"
SB2       = "#1a2030"
STB       = "#0d1117"
BORDER    = "#30363d"
BORDER2   = "#21262d"

CYAN      = "#39c5cf"
CYAN_D    = "#2a9da7"
MAGENTA   = "#c678dd"
GREEN     = "#3fb950"
GREEN_D   = "#2d8f3a"
RED       = "#f85149"
RED_D     = "#b93b35"
YELLOW    = "#e3b341"
ORANGE    = "#d29922"
BLUE      = "#58a6ff"
PURPLE    = "#bc8cff"
DIM       = "#8b949e"
DIM2      = "#6e7681"
WHITE     = "#e6edf3"
ENTRY_BG  = "#010409"
BTN_BG    = "#1c2128"
HOVER_BG  = "#2d333b"

FONT      = "Consolas"
FONT_MONO = "Courier New"

LEVEL_COLOUR = {
    "STRONG":   GREEN,
    "MEDIUM":   YELLOW,
    "WEAK":     RED,
    "CRITICAL": RED,
}

SCORE_VALUE = {"STRONG": 100, "MEDIUM": 60, "WEAK": 25, "CRITICAL": 5}

# ─── SECURITY DATA ───────────────────────────────────────────────────────────
COMMON_PASSWORDS = {
    # Top 100 most common
    "password","passw0rd","123456","12345678","123456789","qwerty","qwerty123",
    "letmein","admin","welcome","iloveyou","monkey","dragon","football","abc123",
    "111111","000000","password1","trustno1","root","toor","hunter2","test",
    "test123","computer","login","master","superuser","sunshine","princess",
    "shadow","superman","michael","jessica","charlie","donald","whatever",
    "qazwsx","passw0rd1","password2","password123","p@ssword","p@$$w0rd",
    "1q2w3e","1q2w3e4r","1q2w3e4r5t","zxcvbn","987654321","12345",
    "123123","1234","1234567","12345678","123456789","1234567890",
    "696969","1111","555555","666666","121212","654321","7777777",
    "1234qwer","pass","pass123","passpass","testtest","hello","hello123",
    "admin123","administrator","root123","changeme","default","guest",
    "guest123","user","user123","temp","temp123","demo","demo123",
    "abc","abcd","abcde","abcdef","abcdefg","abcdefgh","abcdefghi",
    "azerty","baseball","soccer","hockey","tennis","golf","batman",
    "trustno1","thomas","tigger","access","starwars","master123",
    "mustang","harley","ranger","joshua","daniel","george","andrew",
    "jordan","freedom","pepper","summer","spring","winter","autumn",
    "cookie","lovely","secret","monkey123","dragon123","password!",
    "abc@123","@dmin","@dmin123","p@ss","p@ss123","qwerty!","qwerty@",
    "hunter","hunter1","matrix","oracle","mypass","mypassword","mypass123",
    "login123","system","system123","123abc","321654","777777","888888",
    "pass1","pass12","pass1234","pass@1","pass@123","letme1n","l3tm31n",
    "superman1","batman1","spiderman","spiderman1","ninja","ninja123",
    "password@","password#","password$","password%","p4ssword","pa55word",
    "password01","password02","q1w2e3r4","q1w2e3r4t5","z1x2c3v4","asdfgh",
    "asdfghjkl","zxcvbnm","qwertyuiop","1qaz2wsx","1qaz2wsx3edc",
    "love","love123","iloveyou1","iloveyou!","iloveu","lovely1",
}

KEYBOARD_PATTERNS = [
    "qwerty","asdf","zxcv","qwertyuiop","asdfghjkl","zxcvbnm",
    "1qaz","2wsx","3edc","4rfv","5tgb","6yhn","7ujm","8ik,","9ol.","0p;/",
    "qazwsx","qweasdzxc","1qazxsw2","poiuyt","lkjhgf","mnbvcx",
    "zxcvbn","zxcvbnm","qweewq","asddsa","zxccxz","qweasd","asdzxc",
    "qweqwe","asdasd","zxczxc","1q2w3e","1q2w3e4r","1q2w3e4r5t",
]

LEET_MAP = str.maketrans({
    "0": "o", "1": "i", "3": "e", "4": "a",
    "5": "s", "7": "t", "8": "b", "9": "g",
    "@": "a", "$": "s", "!": "i", "+": "t",
    "(": "c", ")": "o", "<": "c", ">": "o",
    "[": "c", "]": "o", "{": "c", "}": "o",
    "|": "i", "%": "x", "^": "a", "&": "n",
})
