# -*- coding: utf-8 -*-
"""Đa Key: gõ tiếng Việt (Telex), Trung (Pinyin), Nhật (Romaji), Hàn (2-set)."""
import bisect, heapq, json, math, os, re, sys, queue, webbrowser, threading, time, random, unicodedata as ud

# ---------- BIỂU TƯỢNG CỬA SỔ (PNG) ----------
ICON64 = 'iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAYAAACqaXHeAAAMQklEQVR42uVbWWxc13n+/nPO3Dtzh9uQohZaa2RJ1BrbSSMntR0ZNew0bhqgwfChqSunaIwgruu0cdPlhRLaIi3a1A7SpHUCNPESFJlJUzRbkeTBChzbtWKXUmoykSw5omWt3Ga9+zl/H2aGIk3SpmiPOGwPwAfOvbj3/N/5/u9f7jmERQ7mQXHkyAFxAMCLJ08SWnC8a/t2PgLgwIEjhuiweVsemsvlJDO3pMFvvGBMuVxOvtl96g2uETMTEWkAGHn+X7cb4N1G8yattY0GvmKZLZ0xDyVVCMZZkvJFIhoBoJkHBXCYicDzGrkQegCBCHzsma/fZUnxUKzNbU4qaQlRs5iIGveC2SyL7UQEIjE9DwAwzHBdTwshntFa/8M7b/md/2jYRET8pgAwMx06dIh2795N/X3R55NJ+36AUXV9MLNuPETHEZgZyrIhZWJZANA6gg4DgAhSJTDDUOmkkpBSwPX8ryWL45/Y/usPhgzG60Gg2caD8vmcyGaz5tjTT+Z7ujs/Mj5R0HW0BUAEGGgdoyOzFt29G5By2iGlXJhOzfJxAFpr+F4VU2NnUZi8ACFknREMBmsCuDvTpQqF0g/kBes3RwCdzWbNTBBmaUA+nxMDAwP6xace++ve3sxHxicKIRFZVwAyICJs3vZudHWvQRxVoCMXUaSXhQFCCKSdJDq33YBSYQNePT0EYzSIJAiQADAxWQhX9XTdNRZPPjxw+73314VRz2FALpeTAwMD+thTj+9RduK4NtpozZLoyj3MBlt3vhfptAO3PF57gBDXeO1n84CNAYPhtK2C74c4NfJsnR9Xpk0EnbRtVXW9973rwMHnGrbO0vDe3mECAJZ40HGSQhuDhvFEBB1H6Nu4C+m2NlRLl0FCgoRcRuNr60dCQggFtzyGZMrG+s17oeN4WqTr0QxKSRZEfzyvCDYU8tVnc6nxKHjZstR1URSbBkBsDKxkGjv2/Cp8d2yZjX6j2G/gtK3ByZHn4FWLEELVWMLMSimK43hKCbl1360fnWrYLGYCcTHwtwoh+qIonmYHEUGbGJ3dawHEMMagVQczw5gQXd19dS2YDpcUxzHbtpUBxf01vcuLaSPz+TwBQIJMb9JOEDPM64gGJ90JHYczqdVyo+aqAVLp9un8YIYRxkoohJFZAwDZ7Dx5HJGgBZ4MIdWyJTxXownMBlIoEBGYF0BpZiTB//OhroVfLnwNDZGaDqniGruYarZPKjX/KwQRhBSQQoCkABiIogi+H4CZ0ag5ViQAxhi0pR08/exP8ehXvg7HcWZFDyJASgnbttHe5qCnpxsbN/Rh185t2L5tC4QQqFRdyGsAgmoO7WtpaqFQxtDxYXS0t18BoFZn1rJ1wzDGwBgGEZBOO9i7px/3fPS38N79N6FSqc6nWyvHBZSSSDsOHCc1DYAxBlprAAQhai4ipYAxBnGscfSF4/jpC8fxewcHcN/v/zY8z1+5GlBLTMz0HzMjlUqivb0NxhiEYYhCoQzXdeE4DhIJhba0AwD40qNPINYaD3zyXpTLlaZpgsI1GlJKFIolfPADt+OhP7oPxWIZWmtcHpvA80eHkP/W91EolJBKJWGMwaqeDL76eB57d+/A+2+7GZVKtSkgiGau/kIlrGXbsG0LnZ3t2Nl/PT5+3z149IufxaaN18H3AwhR618pKfG1J76JIAibxoCmPJWIQFK+qXhpbeB5PqbGJ7Bly0b8+Wfur+tBzXVSqSR+ceI0hkdOIJVMNqUOaQoAcRwj8HzUi6o5ITIMAgRBgFhrCCGQSCRQLBTxzn07cdONe+F6PoQQEEIgCAK8NHwSMqHeMKlqCQ3QWqOjox2PPfkEvv2dH8GyErMiQFvawVM/fg5Dx4ZRKJbwobvvwAOfvBelUqWmE0qhf8dW/OSZo9PsISKcv3CpnjZS64sgEaFSqeLCxcvIZDpnuQERwfN8BEGIQrGEcrk6x006O9pnd/6I4LoemBnNSAdEEwQAURTDdT2EYTQHAK01PM+H6/kIowivtyqKojlZlVQSNF07tDADhBAIfB933nEb9u3px8iJU/jWv/8nkkkbRATX87D/V27Ab3zw11AolrB1yyYEvg8hCMYwwIzXzl2cARqBmdGd6QKEqPf6WhgAIkIYRti3tx/vue19cL73A3wj922kUsnpa1s2b8AHPnw3TLUErc108aOUQqFQxItD/4Nk0oYxBkIQhBDY+o5N9V4Etb4L1Pw8gC4X4breHBcIghBhsYCJiQIqFRfG1IxPd3Xiq4/ncfbsedi2BQYjimL09GRww75dCOr5wYrIBIUgSCnnJC/MDNu2YXVm0CMFhFJgYzA2NoEv/vPjyH3zu2hrS0Nrg4RSGC9O4cMfuhPr169DsViGlGJlALBQZmhbFk6+/AryT34DnufD832MvnoOQ8eGcenSGNra0tPuUCpXsPUdm/Cxg1l4nteU1b+mABhjkEzaOP6zEfzX80MgQUC98ZFMJdHZ2Q7mGlBThSL61q3GZ//yM8h0dcJ1vZVZDBHRdEbXGMlkEo7j1BSda19z4ziG6/oIwxBSSrz/1v349Kc+jr51a1Ctek2hfvMBIEIUxyiXKyCiOXl8AxylFBwnifXXrUV///W44/ZbcPP+G6G1hus21/imiqDv+bhh70488veDUEqBZ8RwAkEqiaRtI5120NXVju5MV61PoA2qrjudV6zIlhjVV3/t2l5s3rx+/gyOud4wYWitEWuNYrEMIlyzhmhTXYDqKXEQRCCancPRfOUzUdPpviwiKGVr769Sy/JWZoDNlUKIGWhsQGlZAN6uUowZsGyQZQNRVAuHCQschUDgvy0g8FUUTWpxczaIQh+Ok6qv1lswXiVgzp5C9NwPwZNjABjUtQqJ/XdAbN5eA2XJIDCEUIjCKtgYkHzzdVOL9eVyaRzdq9biLfVlmEGJBMyZk4ie/j6g6y0zEhCr1kFevxschksGgJmhEklUSqNvHwOYGVImUJq6hDDcjoSVQhz5c7+/Ly5BAHsu1K13I33jLeDJyzUGZHpB7Rmw79br/qUYb6ASNuLYoDBxAVItrocoFssAo2O8dmYYdioDIgE2S9wZRgSEPiiVhty0DXLTDlC6HQj9JXOL2YBASKVX4dzoCOI4WPQCqcVSS6oaC87+8iVs2LIHoV9AFLhvoXUcgqPgCihYesNHWSnYqQxeG/05psbPQSWsRXeQ1dX5l4Xxi2cQ+FX0bdyFVPtqsInBJl6WaFrbqZZAEAQ4feIFlCYvXpXxV50HNECoFMfx8ks/QbqjB+mOHliJ5LJsHItCH9XyFCqlMbAxV238khKhhjswMyrFMZQKl5ZxmyQgSEBIBaHkkj6czAIgjuNFuWHjRUIlILG8g2cUVosZOtYLAzB67hJ2XJ9afBhmbkKjukl6gdqXq8uXJ2o/5GeFwdp/r5wehevV2k/N+A63nEMIAc8LcHp0dKb9s/OAQrGAS5fHlqUsbW7txZBSYmxsAlOTRZ656AIAhod3MQB0dqbHR0fPoep69H+FBY39Sp4fiDOjryGdtMfmZIKHDx9mAFjb1nXac72Lp06dISmlqe225BW98gBDSsmnT52hQqFUWrO69xcAkM3mzUwX4FwuJ3/3Tz5XTdjWDwtTUxj5+UmjlISUsn4uiFeU4Y29hlYigRMnX9Hj4xNs2YkjBx/4m4lcLisbh6imnT2fr/mEYXyeQTh79jz+e+gl9n0flpWAUqqlN0rPrFuUkrCsBMIwwrGfjeCXr4xCSknM+uH5osP0yGWzciCf1587/IlHujrbH5ycLIaWbVl9fWuwevUqpB0HSsmWBqDRTr88NoHz5y/C84KwO9NhFUvVxz49+E/3ZrNZmc/n9YL9yVw2K6YyGeFtUN9pa3PuKpUrcRxpIZUUyaQNy7JalgnMjCiM4AcB4ig2Uind2ZFOVKruM6kovvM81vmHDs0+Q0jz9SyIgMHBg3bGav9yyk7co41BEERsjNGtrgX1s4QyaSdIKQnfD//NK7gf+9O/+5fyfGcHaaHGTQOlR/7qD7JS0EMMfo9tWWh1GWAAYRgBzEMG5uEH/+JLT9TZsbiDkzOvDQ4O0uHDtUPIX/jbT93EOr6ZwZuMZrs1sz0KiehVCBz9wz/7x6MNw+unv5ZG3Vwu29qq9xbnvmhCZ7NZuWvXLjoA4EiLGtyY2+6RER7I581iekz/C3v96yYEoRBiAAAAAElFTkSuQmCC'
ICON16 = 'iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAACgElEQVR42nWTy29NURTGf2vvfe6j92qKqrd4RQcqUvEYmHhNRJiKmPgTECIGBBUSEhMxJiRITMRIYlAGZdIwE1KvoEqvi7buPff0nL2XQetx0ZWswUpWfsn3rW+JqoqI6JPey5uskxWNFASE/5SCFiLwnoHuTft6VVWciOjjB1ePlkrFM20z51Ka1gaqE+tAE0uE2tgII1+GePzg2nER6ZG3D+/OqCRDr9tnz2/tmLsk89m4iAjGCCKC9wEfPNYYVMG6nA4PvXGVT+9qxpaXuGrytVUVMTYihNSG4EVVGR9PybxnWrlEuaXI91odVUWMqLEOgGB8q4ucDT6d1KgQRY7h4SoHDp+iVGohjhvs3LGNPbt3EceNJknO2eD+NsoYw8joGIMfPnHm1GEQ4dCR0yxftpj161bTSNLm/SaXVbHW0veonzRN6XvUz5bt21i4YB7Pnr/A5XKo6tQAESHLMrZu3ohzjg3rurl+5QaDHz6ypruLNEkw0nzhfySoKvl8jlVdndy8dQcRoefEIbpWdlKvx7goNxVAEIE0zZgxvY2LF06iIhQKeQiBWj1GRCbzIf8CfJZijCOIR4DgIvzTfkZ9wK5cixFBAWMcPvttpGsQY6xl9FuFXL5IS7kVNEAco4s6ASEkCQEFMYxVK4x+q2CMhaSBq3z+YubMbEdDYPDtAM5FTdH9FZDJyrKUKHKIWKqfq8a25Yp23oJZ+zs62vPGGG+tqLVmoo1M9M/ZGo2iKBQKefN+cCjtvd93zl26dru6dPmcc+ONpKdQzDvVKV7xD/saScLLV+/On714qyI/3/nYwb1by6V8Z5oGVPW/DBHRKDJ8r9UHei7cvKeq8gOuNB7Bxm0pIgAAAABJRU5ErkJggg=='

# ---------- CÀI ĐẶT ----------
DEFAULTS = dict(zod=3, tet=True, catsize=100, cat=False, catkey=True, catcolor=0, mode=0, hot=0, free=True, new=False, restore=True, sound=True,
                macro=False, macro_off=False, dialog=True, expanded=False)
OPT, MACROS = dict(DEFAULTS), {}
DATA = os.path.join(os.environ.get('APPDATA') or os.path.expanduser('~'), 'DaKey')

def parse_macros(text):
    MACROS.clear()
    for line in text.splitlines():
        k, sep, v = line.partition('=')
        if sep and k.strip() and v.strip(): MACROS[k.strip()] = v.strip()

def load_cfg():
    try:
        with open(DATA + '.json', encoding='utf-8') as f: OPT.update(json.load(f))
    except (OSError, ValueError): pass
    try:
        with open(DATA + '_gotat.txt', encoding='utf-8-sig') as f: parse_macros(f.read())
    except OSError: pass

def save_cfg():
    with open(DATA + '.json', 'w', encoding='utf-8') as f: json.dump(OPT, f)

def save_macros(text):
    parse_macros(text)
    with open(DATA + '_gotat.txt', 'w', encoding='utf-8') as f: f.write(text)

def invalid(word):
    """Nguyên âm bị phụ âm chen giữa: không phải âm tiết tiếng Việt."""
    v = VOWELS
    return bool(re.search(f'[{v}][^{v}]+[{v}]', split_tone(word)[0].lower()))

# ---------- NÚT MÀU: (màu nền, icon PNG) ----------
BTN_ICONS = {
    'close': ('#16a34a', 'iVBORw0KGgoAAAANSUhEUgAAABIAAAASCAYAAABWzo5XAAACfUlEQVR4nH2UTUhUURTHf+eOIxnYoo9FhgpBuQmk1CEEJTErK7NwEVFR2dJNmjgDQxTRs/eWIS2EVoqLEjdmuIxSCyyIoJGWlfkRKQlB2Ize08L3nuOg3c3l3fvO79zz53+OaHoJgHgiKQCe62g8kdwDNAF1wAHAAF+AV8Bzz3W++THGcx0LIJpeIp5Iiuc66l/eBtqBfWy+FoFe4L7nOn8DmHR1tIn/w3ZgEGj0vy2gQHCv/h7x93dAs+c6c/FE0khXR1vEDxoFTgJpIJoF2LCMMaqqK6oaBT4C1cCy8VxnFbiVBcnfCiIiWGtFVaMikgHKge6gtF3AZ2BnkHQriKpy5vQpJiff83NhQUVEVXUFKDfAeWD3/yDGGFSVEw3Hqa2tobOznZLiYlFV9Su4aoAGX0gNMudCrLXEqiqpr68Lz9OZNL4ECtQbYL9/IACqSkHBtg2QsrKDtLRcCCE9PY+Zn/+BrGUVoMQEgOAlpaUl3Lt7h+ZzTVhrKSraS+uNayGkv3+A7zOzoWaBhHnANFABqIhw5fIlAKqrj5KXF6GysiKEDA+P8Ck1Fb6UdZ/NGeBldlm9vU/CwFisCmPW9B8bG2fizdtsSAACeG2AIeC3qoqI6MLiIt0PvQ2Cp1JTjLwYzYUEYlugL+i1B0ASyIhIVFXZUVhI683rzM7M8mxwKFcTgAxrHTDguc6VoEWiwARwBEj7sE3dnQOZBg4DvwygnussA2eBD0C+X+aqMcYaYwKPWWDVB0WBr0Cj5zqLAMZzHeuPgjmgBngE/FHViLXWWGsDrxjWOj8D9AExz3VS4RjJGmzhkIonkoeAi8Ax1g07DYwDTz3XmcyN+QcrrRpm37HFqAAAAABJRU5ErkJggg=='),
    'quit': ('#dc2626', 'iVBORw0KGgoAAAANSUhEUgAAABIAAAASCAYAAABWzo5XAAACl0lEQVR4nG2US0hVQRjHfzPHKxIIQgVK5CISMgJf0SIIiogQitpIGwPvpVOG2RMp7EFZ3UVGr10dmwOiVkSbDFqVFFloi2hRbisXbrooXQizOzMt7sz16m3gMMz5vv+f7/+9hF2YAyCZCgVArCKbTIWrgb3ADqAOkMA34A0wGqvoh8PIWEUGQNiFOZKpUMQqss54BjgFrOH/JwPcB/piFf3xZKKjvU04hxXAU6DVvQ1gAW+37g7c/RHYF6toJpkKpehobwsc6CWwG1gIZJDwBNroPFoGaKMJZGC10TkgAXwGtgLzMlaRBk56EqBcGy200R5YIBFCoI0WjuQv0ACkYxUZmUyFK4FeF1UZQEVFBen0VTa3tOAJa2vXoh4+oLmp0UdY5jBHk6lwgwT2A6ucUQYy4OKFXmqqq+nq6mRjfT01NTVcuXwJgO7uLqqqqjDWiEAGFigHDpYBu1wiLYCxhuejL+g8EgLQ03N6ScmGhkbI/soihfQyLbBTAutcYoU2GikkExOT9PffKqn7wIDi1esxioog3Fcri8qLjwhgdm6uhOhnJlPyzx0hgWkvTYg8Z13detLX+0q8z53tobGxoVBNFntrRgJjPiopJFJIDoeHlsgplnni+DGfbFyyAd5K4BmQdWTWWMON/pvkcjlGRh4z/v4DX6emuH3nHgDDw4+WJ9sAg37WrgHnyTdZoliOk4A2msrKSrLZrDd53+FYRe1+RBLAONCMGxFttBBCYK0tEPrcaKM9yTTQBMxKwMYqmgf2AJ9wIwJoa60fXKuNNoEMtCt7AvgOtMYqygDIWEXGrYIZYBtwF/hNfsp9ewhAaqMDJ2kQ2BKr6EthjRQttsKSSqbCTcABYDuLDTsNvAOexCqaXI75B3AtMxz7td+xAAAAAElFTkSuQmCC'),
    'up': ('#2563eb', 'iVBORw0KGgoAAAANSUhEUgAAABIAAAASCAYAAABWzo5XAAACc0lEQVR4nG3UT2gdVRTH8c+9k5fEZ8Cixo1gQHAnlEZwIdQ/iEhB0Z1QqdBF8yCItqYFqSgoxV1BXQzMFDfdiIgrF678V+tGQa0gmKySFhOwFAsSqWneXBfvznP64t3MnTPnfO/vnLnnhLRzHSwNlgPUVZmWBsvzeBZP4AFErOMbfFZX5eUcE+uqbCCkneuWBsuhrsqUP67gBO71/+saKrxTV+U/LSwcO3o4ZIc+PsGh/N4gxRgDNE2Tsr3Izx/wXF2VW0uD5RiOHT1c5KDP8TR20EMIIUhpFN/ZJ+xmn0t4BDdiXZVDHO9AphFijFJKFhcPeOzRg1JKYowQMuQm9uPdNrW78BvuzJJje/o98/POnHkbnD37ntW1NTFGTdO0ylp1+yOex91dCEz3ek6ffn1c4ZWV4/btu0PTNLJPyKBpHIl4qkMHKSWnTr2m37/tlt/11ptvmJqaGtesA3sy4v5sCK2al468aGFhweSam5vz6isvt5AWFHDfVN6MlYQQXPj2oi++/Nrt/b6TJ0+Ac+c+9PvmptnZWSGEtk5j4BSu4KE2tZSS9fWNcZ3atbFx2R9Xr06KTFnIVsRXXVVt/iEE0zMzY9v0zIwQgqIoJkFwIeJT/NUp3DjNPcentCclo8t8PtZVuYkPjBpzt+u1u7vr50u/WF1ds729Pcm9mWM+qqvyx7ZFevgOizotskfSrZCeUX0P4M+IVFflDTyDn+QWwRBNURSpKIqUUxhmUA8bOFRX5TWIdVU2eRRs4SDex99GXR6Hw2EYDochp1FkNefxcF2Vv47HSGewjYfU0mD5QbyAx/13Ya/gIj6uq/L7yZh/ASTc9d2mOZZaAAAAAElFTkSuQmCC'),
    'down': ('#2563eb', 'iVBORw0KGgoAAAANSUhEUgAAABIAAAASCAYAAABWzo5XAAACaklEQVR4nIXUwWtdRRQG8N/cm+fiJkZI7EpwIbgTioJZCIIiUgpK1Y1QcNFF34O3quQPaEhBRSpVF5feS3ERBBHpqguXouhGQRFa7aZiEvB1U6xJkDZ5946LzH15PgvOZpg5c77zne/MOSHu3wX9wTBAXZWxPxgew6t4EU8iw+/4GtfqqtxKPlldlS2EuH9XfzAMdVXGZFzF23jMg9cdVFivq/J+BxbOnjkd0oMCX+BkOreIIYQAMcaY7vO0/4BTdVWO+oNhFs6eOZ0npy9xAvvooQswuyLG6c3PeA73sroqG5ybAnmoAwkhmJ+ft7CwIBGTbD0c4Dje6VJbxk0spYdZCEGMUVEUPrx0EZxfWzca3dbZErOO3fEMr+HRDmQSNgRZNjnK8zkhhFlmMWXw1hxenkKXhAXj8XgC1DRjMUZHmv8L7KUMT6SLiS5LS0uKovDI4uLEY/HhRUVRWF5enmba+T0+Z6o6He03Xj9lZeXZ6chWV8+BW7d+c/GDS9NaQciwPZvaxsan9vb2PGhdvlxrmmaiQtpHGb7qWHUR9g8OrK1d+A/I+bV1f+3szFYOvslwFbudcDFGWZbZ2d317nvvT0CuXPnEaHRbnudijJ0MweFn3sjqqvwDHzss/RjathVCsLW17fr1GzY3N/3y600hBG3bSuwPks9ndVX+2LVID9/hGf/fIhz+6l7S92n8mSHWVXkPr+AnRy3SoM3zPOZ5HlMKnco9bOJkXZV3IKursk2jYITn8RH+dtjlWdM0oWmakNLIE5sNrNRVeWMyRqYG22RI9QfDp/AmXnD0YbfxLT6vq/L7WZ9/AMMw/9rOnXmJAAAAAElFTkSuQmCC'),
    'help': ('#7c3aed', 'iVBORw0KGgoAAAANSUhEUgAAABIAAAASCAYAAABWzo5XAAACrUlEQVR4nHWUwUsUURzHP+83q4ibly1tLfNgdamgQ0nkqYiIoKhOXbZDLOEMDFRERB0yLSmSonJopr/ApEslkXSJwjpUGHYyCqyEtiJBUWHT2fc67Mw2yvYuM+/3e9/v+35/772fMgvTANiOqwAC3zO24zYCB4HdwEZAgC/AC2Ao8L1vEUYC39MAyixMYzuuCnzPRMkzwGlgLdXHFHAP6Al8709MpjrzORUtqAceAPsBRERrrQ0Q542IoLW2ovlb4FDgewXbcUV15nMWoIGnwD5gQURqtNaqubmZjp07sKwUb9+9Y2LiCyJitNYhUAOMAR1AMbZ2GrgZkdRqrWnfvo18/vgSTw8fPWZ4+BmRssWI7Hbge6dUZz63EhgHMgBKKVmRTtPXdw2A37+nKBaLtLSUS3ap+zI/fvyMlRkgBLYKcBhYFdVFjDFks1kAZmZmuNjVzZXeq8zOzgKwedOmWKACDFALHEsBe6OA0VoD8OnzZ2zHrVhqbV1HQ0MDAHPz80m3MdmeFNAWBRTLhlKKxsZVXDh/rhIbG/uAUgpjDAlca+p/BADp+np6urvKSubmuHHzNsViMUlUgQgwGVtLZowxFUKA6303KBQKiEiSJP4ppIDnwJHlqgAWw5DR0ffU1dURhqVqSuLJS9WZz62hfPzpZK1ikFKKlGWxGIbV9tLRt10C3/sO3KH8MMNkjZqaGvHv9tPff4sN69cDICIVwRFmIPC9UbEd1wKuAKOUb+qCUsoYY8hkMpWts9nVS1xHayeBk7bjigAm8L0icAB4D9RqrZWIlMbHP+qB+4NmaOiJGXn1WgOl6K7VAF+B/YHvTcG/NiKB72nbcdNAL3CCcjeoegbAAHA28L1flTaSaGyVJmU77hYROaq13pWyrDZAhaXSJDACDAa+92Y55i/tnShRq89gNQAAAABJRU5ErkJggg=='),
    'info': ('#0891b2', 'iVBORw0KGgoAAAANSUhEUgAAABIAAAASCAYAAABWzo5XAAACTUlEQVR4nIXUP4hdRRQG8N/Me/fBajpNGhMLQVhBEMU1IAhKMCGgaGchpg02wbAXHggBsRAuTKOdoBZpJASDYGG5umoEBcViiVX8s7j7mmBIjJvdzd6xeHPfXpesnmbune87H+ffnJC3roO6HgdIqcl1PT6IF/EcHkbEr/gSn6XU/F58YkpNCyFvXVfX45BSkwu4iLN4wN3tGt7H2yk1m51YWDxzOhTCPbiIk+W/RUaH53IOyvk9XkqpWa/rcQyLZ04PitPnOIGtEEKVcw7VaOTUqVcduPeADz78yK2/bgkh5JzzHVT4CU/jdkyp2cEbnQhGIYYAR48ueGR+3pEjh504fhwUrMI2HsM7KTVtrOvxfXizRDWE3E6zuHr1l1lhVlZW9LHCbfF6XY/nh3gZ95fLCDlPyWt/rDl37i3DqnLzxg19rNSuxQivRTxfCjljdBYHUc7Z5uamYVXthTuxjGNDPFQuwgwNQc7ZoYOH1PVZcOnSpy5f/lYcRO1O2xcKeDD2Be4WUWej0Wg/GoSI1f1S61uvNv+6Lud6xNJ/RfU/1gktR3yCm3YLt8vabfV+EXWdOx9Tatbwnmnr7/RZ/RoNh8O9ItvF5+OUmh+6J1LhGzxhOt0VwtzcnIWFJw0GA1eu/GwymXQd3S6cVTyOPyNySs1tvIAfTQcsYGdjY6NdXv4qLy19kSeTSYudkmKF33AypeYaxJSatqyCdTyDd/G36SvvxiOU70FJ6TyeSqlZma2R3mKbLam6Hj+KV/Cs3YFdxde4kFLz3V6ffwCJI+44+H0TPwAAAABJRU5ErkJggg=='),
    'reset': ('#ea580c', 'iVBORw0KGgoAAAANSUhEUgAAABIAAAASCAYAAABWzo5XAAACzElEQVR4nG2Uz2tUVxTHP+e8JhEz3dQWNDFZFJT8gmCNWgWpUUQERW0Xbkxi/oOKmwd3IZQ8mU2r7a4bRcVF0RSxiyIuJG0Ff0zqSgz+ADODZqGik+hoXzv3uJh7p431weXx7vme7zvf7z33iOUvAMiyogA4l1qWFT8BdgPDwCpNVM3soXmbAn5xLi2HHHUu9QBi+QuyrCjOpRaCh4FDQCfvf54BPwLfOJf+Fclk4kgqAbAUOAfsBBAVLyLm6146Ojt4+uSp5XkOkAT8TWCPc+lclhVVAQ2ByUCSi4oB6us+2bptWMcPjmqe54kmmgAG/A2sA37NsuJSAHUurQNfAzsCSSsgIsKXX+1l4+cbACh8WMDXG3YALYFsEDgapS0DZoCPgiQFGB8fY8Xy5YvMuXv3Hucnf46fZt4M+AcYVGAv8HEIRplMTf3+P5dXr17F2OgI5i1WZkArMKLA9rBhQATx4P4Djh3/gWAwZ86cBaCzs4Pe3h7MG5poJNumwKeBPZ4e5g1RofaqxrffHadUmqZcrnDt+g0ABgb6IzTmdWsk0KShqru7C+dSxkZHmpIuXbqMqLAwPw/AkiVt76oWBSqAmZkBVKvVpoSVXSvjSQGwadNGAGZny83iw3vuA+AKsC9oplqd587MDL09PYyNHqBUmmbh5UvWDa2lvb0dgNL0n4gK8efAb0qjERcAMTMTFS5cuMijR48BGBpay/CWLygUCgCcOHmK2qta9FIAD5yOd20CcDSarCXW3dffS39fH21trZTLFW6Wpnlde92oxlvEnnUuPSATR9IkbFwFPgNyoEVUJLbCYlcXkVSANcBzBcy59A2wC7hFo8HEvNU1Ua+JWlheVOqBvAWYBXY6lz6Dxl3zYRTMAZuB74EakPi6V1/3EpaatyTIPw2sdy693Rwj/xlszSGVZcUBYD+whX8btgL8AfzkXHrj3Zy334ZCuRpFovIAAAAASUVORK5CYII='),
    'list': ('#db2777', 'iVBORw0KGgoAAAANSUhEUgAAABIAAAASCAYAAABWzo5XAAACCElEQVR4nJ3UMYhVRxQG4G/mvifsRhvjVoKFYBcQE0gRECIiQVDUKk0EOxsvPE1SpZMklcqVqWwXLEJIlSKlKNpoIRZCyqjFFqtki43ouncmxZvrruuuqD9cZi5nzs/8859zQllZAm07CZBSV9p2MofjOIR9iPgHN/FnSt3jmhNT6jKEsrKkbSchpa7U4Pc4j902xzNcw8WUupcDWTh39kyoB2bxO47W/4yCIV7q2tT1Hk6k1C207SSGc2fPNDXpL3yDldg041LKQPAGQgillLJach7jAb7Ci5hS12MykGBb7vtQcrbZV2NjvMJ+/DpI+xR/YyfMzM7EH3+4YPuOHfrVVSG8fbFLlztPFxdLiLGUnFexf4ST2BVizCXnGGNjbm5ui3eeYtQ06ttlbMPpEY6glJwL/Le8rG0n7yQaUHIOpiYcHmEvQogxlJzNzM54T2li04Tc9wF7RtbsBR8gbT3CCE/wxcdIy30/1NnCCDdwaghulLYZLl+56uniouoa3BrhD/yCT1BibMIHSBucmx967Wf8ZFpk4/fStXb2ekrdd0OLjHEHn5tW99gGE7YgeYID+DeipNS9wDHcNy2wgN5a45a670OMKskjHE2pewYxpS7XUbCAg7iK56ZdHitpqPum5PwK8/gype7h6zGybrC9HlJtO/kM3+JrtWCrjNv4LaXu7sac/wELt/0v2TpatQAAAABJRU5ErkJggg=='),
}

# ---------- NGÔN NGỮ GIAO DIỆN (Việt | Trung | Nhật | Hàn) ----------
TR = {r.split('|')[0]: r.split('|')[1:] for r in """Đang bật|已开启|オン|켜짐
Đang tắt|已关闭|オフ|꺼짐
Bộ gõ Việt, Trung, Nhật, Hàn|越、中、日、韩输入法|越・中・日・韓の入力ツール|베트남어·중국어·일본어·한국어 입력기
Tiếng Việt|越南语|ベトナム語|베트남어
Chữ Hán|汉字|漢字|한자
Tiếng Hàn|韩语|韓国語|한국어
Bảng mã|编码|文字コード|문자 코드
Phím chuyển|切换键|切替キー|전환 키
Gõ phím|输入|入力|입력
Gõ tắt|缩写|短縮入力|단축 입력
Hệ thống|系统|システム|시스템
Cho phép gõ tự do|允许自由标调|自由な声調入力|자유 입력 허용
Khôi phục từ gõ sai|还原错误单词|誤入力を元に戻す|잘못 입력한 단어 복원
Đặt dấu kiểu oà, uý|使用 oà, uý 标调|oà, uý 式の声調位置|oà, uý 성조 표기
Chuông khi bật/tắt|开关提示音|切替音を鳴らす|전환 알림음
Cho phép gõ tắt|启用缩写|短縮入力を使う|단축 입력 사용
Gõ tắt cả khi tắt tiếng Việt|关闭越南语时也缩写|ベトナム語オフでも短縮|베트남어를 꺼도 단축 입력
Bảng gõ tắt...|缩写表...|短縮表...|단축어 목록...
Bảng gõ tắt|缩写表|短縮表|단축어 목록
Mỗi dòng: từ tắt=nội dung (ví dụ vn=Việt Nam)|每行：缩写=内容（例如 vn=Việt Nam）|1行ごと：略語=内容（例 vn=Việt Nam）|한 줄에 하나: 약어=내용 (예: vn=Việt Nam)
Lưu|保存|保存|저장
Bật hội thoại này khi khởi động|启动时显示此窗口|起動時にこの画面を表示|시작할 때 이 창 표시
Khởi động cùng Windows|开机启动|Windows と同時に起動|Windows 시작 시 실행
Khôi phục mặc định|恢复默认|既定値に戻す|기본값 복원
Mở rộng|展开|詳細を開く|펼치기
Thu nhỏ|收起|詳細を閉じる|접기
Hướng dẫn|帮助|ヘルプ|도움말
Thông tin|关于|情報|정보
Kết thúc|退出|終了|종료
Đóng|关闭|閉じる|닫기
Telex: s f r x j là dấu; aa ee oo dd aw ow uw.|Telex：s f r x j 为声调；aa ee oo dd aw ow uw。|Telex：s f r x j は声調、aa ee oo dd aw ow uw。|Telex: s f r x j 는 성조, aa ee oo dd aw ow uw.
Pinyin có dấu: ni3hao3.|带声调拼音：ni3hao3。|声調付きピンイン：ni3hao3。|성조 병음: ni3hao3.
Ctrl+Alt+1…6: đổi ngôn ngữ.|Ctrl+Alt+1…6：切换语言。|Ctrl+Alt+1…6：言語を切替。|Ctrl+Alt+1…6: 언어 전환.
Đa Key - Chương trình bàn phím đa ngôn ngữ|Đa Key - 多语言键盘程序|Đa Key - 多言語キーボードソフト|Đa Key - 다국어 키보드 프로그램
Bản quyền (C) 2026 Shark Vũ (Vũ Trung Kiên)|版权所有 (C) 2026 Shark Vũ (Vũ Trung Kiên)|著作権 (C) 2026 Shark Vũ (Vũ Trung Kiên)|저작권 (C) 2026 Shark Vũ (Vũ Trung Kiên)
Đa Key là chương trình bàn phím cho Windows, hỗ trợ gõ tiếng Việt, tiếng Trung, tiếng Nhật và tiếng Hàn.|Đa Key 是 Windows 键盘程序，支持越南语、中文、日语和韩语输入。|Đa Key はベトナム語・中国語・日本語・韓国語に対応した Windows 用キーボードソフトです。|Đa Key는 베트남어, 중국어, 일본어, 한국어를 지원하는 Windows 키보드 프로그램입니다.
Tác giả:|作者：|作者：|제작자:
Bật/Tắt bộ gõ|开启/关闭输入法|入力のオン/オフ|입력기 켜기/끄기
Mở bảng điều khiển|打开控制面板|設定画面を開く|제어판 열기
Đa Key - đang tắt|Đa Key - 已关闭|Đa Key - オフ|Đa Key - 꺼짐
Đa Key - đang bật|Đa Key - 已开启|Đa Key - オン|Đa Key - 켜짐""".split('\n')}
REV = {t: k for k, v in TR.items() for t in v}
LANG = [0]

def tx(text):
    """Dịch từng dòng sang ngôn ngữ giao diện đang chọn."""
    out = []
    for line in text.split('\n'):
        core = line.strip(); src = REV.get(core, core)
        new = TR[src][LANG[0]-1] if LANG[0] and src in TR else src
        out.append(line.replace(core, new) if core else line)
    return '\n'.join(out)

# ---------- HƯỚNG DẪN: theo thứ tự Việt, Trung, Nhật, Hàn ----------
HELP = [
 [("Chung", "1. Bấm ô ngôn ngữ, hoặc Ctrl+Alt+1…6, để chọn kiểu gõ.\n2. Bật/tắt: phím chuyển (Ctrl+Shift hoặc Alt+Z),\n    hoặc bấm biểu tượng ở khay hệ thống.\n3. Nút Đóng / X: ẩn xuống khay. Bấm đúp biểu tượng để mở lại.\n4. Thoát hẳn: nút Kết thúc, hoặc chuột phải vào biểu tượng.\n5. Gõ tắt: bật ở thẻ Gõ tắt, thêm vn=Việt Nam, gõ vn rồi Space.\n\nLưu ý: tắt UniKey trước khi dùng. Muốn gõ trong game chạy\nquyền quản trị thì chạy Đa Key bằng quyền quản trị."),
  ("Tiếng Việt", "Dấu thanh:  s sắc, f huyền, r hỏi, x ngã, j nặng, z xóa dấu\nChữ cái:  aa=â  ee=ê  oo=ô  dd=đ  aw=ă  ow=ơ  uw=ư\n\nVí dụ:  tieengs Vieetj  →  tiếng Việt\n             dduowngf  →  đường\n\nGõ lặp phím dấu để bỏ dấu:  ass  →  as"),
  ("Trung", "Chữ Hán: gõ pinyin, bấm Space hoặc số 1–9 để chọn.\n    nihao + Space  →  你好\nThêm từ: tạo file pinyin.txt cạnh phần mềm,\nmỗi dòng dạng:  beijing 北京\n\nPinyin có dấu: gõ số thanh sau âm tiết.\n    ni3hao3  →  nǐhǎo\n    1–4 là bốn thanh, 5 thanh nhẹ, v là ü"),
  ("Nhật", "Gõ romaji, chữ tự đổi sang kana.\n    konnichiha  →  こんにちは\n    gakkou  →  がっこう  (gõ đôi phụ âm ra っ)\n    nn hoặc n'  →  ん\n    -  →  ー\nChọn Katakana để ra chữ カタカナ."),
  ("Hàn", "Dùng bàn phím 2-set chuẩn Hàn Quốc.\n    dkssud  →  안녕\n    gksrmf  →  한글\nGiữ Shift để gõ ㅃ ㅉ ㄸ ㄲ ㅆ ㅒ ㅖ.")],
 [("常规", "1. 点击语言方块，或按 Ctrl+Alt+1…6 选择输入方式。\n2. 开关：切换键（Ctrl+Shift 或 Alt+Z），或点击托盘图标。\n3. “关闭”或 X：最小化到托盘，双击图标重新打开。\n4. 完全退出：“退出”按钮，或右键图标。\n5. 缩写：在“缩写”页启用，添加 vn=Việt Nam，输入 vn 后按空格。\n\n注意：使用前请关闭 UniKey。游戏以管理员运行时，\nĐa Key 也需以管理员运行。"),
  ("越南语", "声调：s f r x j，z 删除声调\n字母：aa=â ee=ê oo=ô dd=đ aw=ă ow=ơ uw=ư\n例：tieengs Vieetj → tiếng Việt\n重复按键可取消：ass → as"),
  ("中文", "汉字：输入拼音，按空格或数字 1–9 选字。\n    nihao → 你好\n添加词语：在程序旁建立 pinyin.txt，每行如 beijing 北京\n\n带声调拼音：ni3hao3 → nǐhǎo（5 为轻声，v 为 ü）"),
  ("日语", "输入罗马字自动转为假名。\n    konnichiha → こんにちは\n    gakkou → がっこう\n    nn 或 n' → ん，- → ー"),
  ("韩语", "使用标准两套式键盘。\n    dkssud → 안녕\n按住 Shift 输入 ㅃ ㅉ ㄸ ㄲ ㅆ ㅒ ㅖ。")],
 [("基本", "1. 言語ボタンか Ctrl+Alt+1…6 で入力方式を選びます。\n2. オン/オフ：切替キー（Ctrl+Shift / Alt+Z）かトレイのアイコン。\n3. 「閉じる」や X はトレイに格納。ダブルクリックで再表示。\n4. 終了：「終了」ボタンかアイコンを右クリック。\n5. 短縮入力：有効にして vn=Việt Nam を登録し、vn＋Space。\n\n注意：UniKey は終了してください。管理者権限のゲームでは\nĐa Key も管理者として実行してください。"),
  ("ベトナム語", "声調：s f r x j、z で削除\n文字：aa=â ee=ê oo=ô dd=đ aw=ă ow=ơ uw=ư\n例：tieengs Vieetj → tiếng Việt\n同じキーをもう一度で取消：ass → as"),
  ("中国語", "漢字：ピンインを入力し、Space か 1–9 で選択。\n    nihao → 你好\n単語追加：pinyin.txt に beijing 北京 の形式で記入。\n\n声調付き：ni3hao3 → nǐhǎo（5 は軽声、v は ü）"),
  ("日本語", "ローマ字がかなに変換されます。\n    konnichiha → こんにちは\n    gakkou → がっこう\n    nn か n' → ん、- → ー"),
  ("韓国語", "標準の 2 ボル式配列です。\n    dkssud → 안녕\nShift で ㅃ ㅉ ㄸ ㄲ ㅆ ㅒ ㅖ。")],
 [("기본", "1. 언어 칸 또는 Ctrl+Alt+1…6 으로 입력 방식을 고릅니다.\n2. 켜기/끄기: 전환 키(Ctrl+Shift, Alt+Z) 또는 트레이 아이콘.\n3. 닫기/X: 트레이로 숨김. 아이콘을 두 번 눌러 다시 엽니다.\n4. 종료: 종료 버튼 또는 아이콘 오른쪽 클릭.\n5. 단축 입력: 켠 뒤 vn=Việt Nam 추가, vn 입력 후 Space.\n\n주의: UniKey를 먼저 끄세요. 관리자 권한 게임에서는\nĐa Key도 관리자 권한으로 실행하세요."),
  ("베트남어", "성조: s f r x j, z 는 삭제\n글자: aa=â ee=ê oo=ô dd=đ aw=ă ow=ơ uw=ư\n예: tieengs Vieetj → tiếng Việt\n같은 키를 다시 누르면 취소: ass → as"),
  ("중국어", "한자: 병음 입력 후 Space 또는 1–9 로 선택.\n    nihao → 你好\n단어 추가: pinyin.txt 에 beijing 北京 형식으로 작성.\n\n성조 병음: ni3hao3 → nǐhǎo (5는 경성, v는 ü)"),
  ("일본어", "로마자가 가나로 바뀝니다.\n    konnichiha → こんにちは\n    gakkou → がっこう\n    nn 또는 n' → ん, - → ー"),
  ("한국어", "표준 두벌식 자판입니다.\n    dkssud → 안녕\nShift 로 ㅃ ㅉ ㄸ ㄲ ㅆ ㅒ ㅖ 입력.")],
]

# ---------- TIẾNG VIỆT ----------
TONES = {'s':'\u0301','f':'\u0300','r':'\u0309','x':'\u0303','j':'\u0323'}
VOWELS = "aăâeêioôơuưy"
nfc = lambda s: ud.normalize('NFC', s)

def split_tone(w):
    d = ud.normalize('NFD', w)
    tone = next((c for c in d if c in TONES.values()), '')
    return nfc(''.join(c for c in d if c not in TONES.values())), tone

def put_tone(w, tone):
    low = w.lower()
    idx = [i for i, c in enumerate(low) if c in VOWELS]
    if len(idx) > 1 and (low[:2] == 'qu' or low[:2] == 'gi'): idx = [i for i in idx if i != 1]
    if not tone or not idx: return w
    marked = [i for i in idx if low[i] in "ăâêôơư"]
    if marked: i = marked[-1]
    elif len(idx) >= 3: i = idx[1]
    elif len(idx) == 2 and idx[-1] < len(w) - 1: i = idx[1]
    elif len(idx) == 2 and OPT['new'] and low[idx[0]:] in ('oa', 'oe', 'uy'): i = idx[1]
    else: i = idx[0]
    return w[:i] + nfc(w[i] + tone) + w[i+1:]

def telex(word, key, keys=''):
    """Trả về (từ mới, True nếu người dùng vừa bỏ dấu bằng cách gõ lặp)."""
    w, tone = split_tone(word); k = key.lower(); low = w.lower()
    case = lambda new, old: new.upper() if old.isupper() else new
    sub = lambda i, c: w[:i] + case(c, w[i]) + w[i+1:]
    has_v = any(c in VOWELS for c in low)
    if k in TONES and has_v:
        if tone == TONES[k]: return w + key, True
        return put_tone(w, TONES[k]), False
    if k == 'z' and tone: return w, False
    if k in 'aeo':
        hat = {'a':'â','e':'ê','o':'ô'}[k]
        for i in range(len(w)-1, -1 if OPT['free'] else max(len(w)-2, -1), -1):
            if low[i] == hat: return put_tone(sub(i, k), tone) + key, True
            if low[i] == k: return put_tone(sub(i, hat), tone), False
    if k == 'd' and low[:1] == 'd' and (OPT['free'] or len(w) == 1): return put_tone(sub(0, 'đ'), tone), False
    if k == 'd' and low[:1] == 'đ': return put_tone(sub(0, 'd'), tone) + key, True
    if k == 'w':
        if len(w) == 1 and low == 'w':
            return put_tone(case('ư', w), tone), False
        i = low.rfind('uo')
        if i >= 0: return put_tone(w[:i] + case('ư', w[i]) + case('ơ', w[i+1]) + w[i+2:], tone), False
        i = low.rfind('ươ')
        if i >= 0: return put_tone(w[:i] + case('u', w[i]) + case('o', w[i+1]) + w[i+2:], tone) + key, True
        for i in range(len(w)-1, -1, -1):
            if low[i] == 'ư' and 'u' not in keys[:-1].lower():     # ư do gõ w đơn: gõ lặp trả lại w
                return put_tone(sub(i, 'w'), tone), True
            if low[i] in 'ăơư': return put_tone(sub(i, {'ă':'a','ơ':'o','ư':'u'}[low[i]]), tone) + key, True
            if low[i] in 'aou':
                if low[i] == 'u' and i and low[i-1] == 'q': continue
                return put_tone(sub(i, {'a':'ă','o':'ơ','u':'ư'}[low[i]]), tone), False
        return put_tone(w + case('ư', key), tone), False
    return put_tone(w + key, tone), False

# ---------- TIẾNG HÀN ----------
L = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"
V = "ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ"
T = ["", *"ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ"]
KEYS = dict(zip("qwertyuiopasdfghjklzxcvbnmQWERTOP", "ㅂㅈㄷㄱㅅㅛㅕㅑㅐㅔㅁㄴㅇㄹㅎㅗㅓㅏㅣㅋㅌㅊㅍㅠㅜㅡㅃㅉㄸㄲㅆㅒㅖ"))
VV = {'ㅗㅏ':'ㅘ','ㅗㅐ':'ㅙ','ㅗㅣ':'ㅚ','ㅜㅓ':'ㅝ','ㅜㅔ':'ㅞ','ㅜㅣ':'ㅟ','ㅡㅣ':'ㅢ'}
TT = {'ㄱㅅ':'ㄳ','ㄴㅈ':'ㄵ','ㄴㅎ':'ㄶ','ㄹㄱ':'ㄺ','ㄹㅁ':'ㄻ','ㄹㅂ':'ㄼ','ㄹㅅ':'ㄽ','ㄹㅌ':'ㄾ','ㄹㅍ':'ㄿ','ㄹㅎ':'ㅀ','ㅂㅅ':'ㅄ'}

def hangul(raw):
    out, l, v, t = [], '', '', ''
    def syl():
        if l and v: return chr(0xAC00 + (L.index(l)*21 + V.index(v))*28 + T.index(t))
        return l or v
    for ch in raw:
        j = KEYS.get(ch) or KEYS.get(ch.lower(), ch)
        if j in V:
            if t:                                   # phụ âm cuối chuyển sang âm tiết mới
                pair = next((p for p, c in TT.items() if c == t), None)
                t, move = (pair[0], pair[1]) if pair else ('', t)
                out.append(syl()); l, v, t = move, j, ''
            elif v and v+j in VV: v = VV[v+j]
            elif v: out.append(syl()); l, v = '', j
            else: v = j
        elif l and v and not t and j in T: t = j
        elif t and t+j in TT: t = TT[t+j]
        else: out.append(syl()); l, v, t = j, '', ''
    return ''.join(out) + syl()

# ---------- TIẾNG NHẬT ----------
KANA = {}
for c, row in zip(['', *"kstnhmrgzdbp"], "あいうえお かきくけこ さしすせそ たちつてと なにぬねの はひふへほ まみむめも らりるれろ がぎぐげご ざじずぜぞ だぢづでど ばびぶべぼ ぱぴぷぺぽ".split()):
    for vw, ch in zip("aiueo", row): KANA[c+vw] = ch
    if c and c != '':
        for vw, small in zip("auo", "ゃゅょ"): KANA[c+'y'+vw] = row[1]+small
KANA.update(zip("ya yu yo wa wo nn n' -".split(), "やゆよわをんんー"))
KANA.update({'shi':'し','chi':'ち','tsu':'つ','fu':'ふ','ji':'じ'})
for c, base in (('sh','し'),('ch','ち'),('j','じ')):
    for vw, small in zip("auo", "ゃゅょ"): KANA[c+vw] = base+small

def kana(raw, katakana=False):
    s, out, i = raw.lower(), '', 0
    while i < len(s):
        if s[i:i+2] == 'nn' and s[i+2:i+3] and s[i+2] in "aiueoy":
            out += 'ん'; i += 1; continue
        for n in (3, 2, 1):
            if s[i:i+n] in KANA: out += KANA[s[i:i+n]]; i += n; break
        else:
            a, b = s[i], s[i+1:i+2]
            if b and a == b and a not in "aiueon": out += 'っ'
            elif a == 'n' and b and b not in "aiueoy": out += 'ん'
            else: out += a
            i += 1
    if katakana: out = ''.join(chr(ord(c)+0x60) if 'ぁ' <= c <= 'ゖ' else c for c in out)
    return out

# ---------- TIẾNG TRUNG ----------
PY = {}
for item in """wo:我握 ni:你呢泥 ta:他她它 men:们门 de:的得地 shi:是十时事市 bu:不部步 le:了乐 zai:在再 you:有又友右 ren:人认任
zhe:这着者 na:那哪拿 ge:个各歌 yi:一以已意衣 er:二儿耳 san:三散 si:四死思 wu:五无午 liu:六流 qi:七起气其 ba:八把吧爸 jiu:九就久酒
ma:吗妈马 hao:好号 hen:很 da:大打答 xiao:小笑校 zhong:中种重 guo:国过果 shang:上商 xia:下夏 lai:来 qu:去取 shuo:说 kan:看
ting:听停 chi:吃 he:和喝河 xie:谢写些 jian:见件间 tian:天田 nian:年念 yue:月越 ri:日 shui:水睡谁 huo:火或货 ai:爱 jia:家加假
xue:学雪 sheng:生声省 zuo:做坐左 xiang:想向像 hui:会回 neng:能 ke:可课客 yao:要药 mei:没美每妹 qing:请情清 ming:名明 zi:字子自
che:车 shu:书树数 cha:茶查差 fan:饭反 cai:菜才财 qian:钱前千 duo:多 shao:少 dou:都豆 ye:也夜叶 dui:对队
nihao:你好 women:我们 nimen:你们 tamen:他们 xiexie:谢谢 zaijian:再见 zhongguo:中国 yuenan:越南 hanyu:汉语 zhongwen:中文
pengyou:朋友 laoshi:老师 xuesheng:学生 jintian:今天 mingtian:明天 zuotian:昨天 xianzai:现在 shenme:什么 zenme:怎么
weishenme:为什么 duoshao:多少 xihuan:喜欢 gongzuo:工作 meiguanxi:没关系 duibuqi:对不起 qingwen:请问 keyi:可以 zhidao:知道""".split():
    k, v = item.split(':'); PY[k] = list(v) if len(k) <= 5 and k not in (
        'nihao','women','nimen','tamen','hanyu','shenme','zenme','keyi') else [v]

def app_dir(): return os.path.dirname(os.path.abspath(sys.executable if getattr(sys, 'frozen', False) else __file__))

RANK = {}                              # thứ hạng phổ biến (nhỏ = hay dùng)
try:                                   # từ điển bổ sung: mỗi dòng "pinyin 词1 词2"
    with open(os.path.join(app_dir(), 'pinyin.txt'), encoding='utf-8-sig') as f:
        for n, line in enumerate(f):
            p = line.split()
            if len(p) > 1:
                PY[p[0]] = p[1:] + [c for c in PY.get(p[0], []) if c not in p[1:]]
                RANK[p[0]] = n
except OSError: pass
KEYLIST = sorted(PY)
MAXKEY = max(map(len, KEYLIST))

def sentence(r):
    """Ghép cả cụm/câu: ít từ nhất, ưu tiên từ phổ biến."""
    best = [(0.0, '')] + [None] * len(r)
    for end in range(1, len(r) + 1):
        for start in range(max(0, end - MAXKEY), end):
            k = r[start:end]
            if best[start] is None or k not in PY: continue
            cost = best[start][0] + 12 + math.log(RANK.get(k, 500) + 2)
            if best[end] is None or cost < best[end][0]:
                best[end] = (cost, best[start][1] + PY[k][0])
    return best[-1][1] if best[-1] else ''

def candidates(raw):
    """Danh sách (chữ, số ký tự pinyin đã dùng)."""
    r = raw.lower(); n = len(r)
    if not r: return []
    res = [(w, n) for w in PY.get(r, [])[:5]]
    full = sentence(r)
    if full: res.append((full, n))
    i = bisect.bisect_left(KEYLIST, r); j = bisect.bisect_left(KEYLIST, r + '{')
    more = heapq.nsmallest(3, (k for k in KEYLIST[i:j] if k != r), key=lambda k: RANK.get(k, 500))
    res += [(PY[k][0], n) for k in more]
    for size in range(min(n, MAXKEY), 0, -1):          # chọn dần từng phần đầu
        res += [(w, size) for w in PY.get(r[:size], [])]
    seen = set()
    return [c for c in res if not (c[0] in seen or seen.add(c[0]))][:90]

def pinyin(raw):
    """ni3hao3 -> nǐhǎo; v = ü; số 1-4 là thanh, 5 là thanh nhẹ."""
    def mark(m):
        v, end, n = m.group(1), m.group(2), int(m.group(3))
        low = v.lower()
        i = next((low.index(c) for c in ('a', 'e') if c in low), 0 if low == 'ou' else len(v) - 1)
        if n < 5: v = v[:i] + nfc(v[i] + '\u0304\u0301\u030c\u0300'[n-1]) + v[i+1:]
        return v + end
    s = raw.replace('v', 'ü').replace('V', 'Ü')
    return re.sub(r'(?i)([aeiouü]+)((?:ng|n|r)?)([1-5])', mark, s)

# ---------- KHAY HỆ THỐNG VÀ TIẾNG TING ----------
if os.name == 'nt':
    import ctypes as C, ctypes.wintypes as W, io, math, os, struct, tempfile, wave, winsound

    u = C.WinDLL('user32'); g = C.WinDLL('gdi32'); sh = C.WinDLL('shell32'); kr = C.WinDLL('kernel32')
    H = C.c_void_p
    PROC = C.WINFUNCTYPE(W.LPARAM, H, W.UINT, W.WPARAM, W.LPARAM)

    class NID(C.Structure):
        _fields_ = [('cbSize',W.DWORD),('hWnd',H),('uID',W.UINT),('uFlags',W.UINT),('msg',W.UINT),('hIcon',H),
                    ('tip',W.WCHAR*128),('state',W.DWORD),('mask',W.DWORD),('info',W.WCHAR*256),('ver',W.UINT),
                    ('title',W.WCHAR*64),('flags',W.DWORD),('guid',C.c_byte*16),('balloon',H)]
    class WC(C.Structure):
        _fields_ = [('style',W.UINT),('proc',PROC),('a',C.c_int),('b',C.c_int),('inst',H),('icon',H),
                    ('cursor',H),('brush',H),('menu',W.LPCWSTR),('name',W.LPCWSTR)]
    class BMI(C.Structure):
        _fields_ = [('size',W.DWORD),('w',W.LONG),('h',W.LONG),('planes',W.WORD),('bits',W.WORD),
                    ('rest',W.DWORD*6),('colors',W.DWORD*3)]
    class ICONINFO(C.Structure):
        _fields_ = [('icon',W.BOOL),('x',W.DWORD),('y',W.DWORD),('mask',H),('color',H)]

    def sig(fn, res, *args): fn.restype, fn.argtypes = res, list(args)
    sig(kr.GetModuleHandleW, H, W.LPCWSTR)
    sig(u.DefWindowProcW, W.LPARAM, H, W.UINT, W.WPARAM, W.LPARAM)
    sig(u.CreateWindowExW, H, W.DWORD, W.LPCWSTR, W.LPCWSTR, W.DWORD, C.c_int, C.c_int, C.c_int, C.c_int, H, H, H, H)
    sig(u.CreatePopupMenu, H); sig(u.AppendMenuW, W.BOOL, H, W.UINT, C.c_size_t, W.LPCWSTR)
    sig(u.TrackPopupMenu, C.c_int, H, W.UINT, C.c_int, C.c_int, C.c_int, H, H)
    sig(u.DestroyMenu, W.BOOL, H); sig(u.SetForegroundWindow, W.BOOL, H)
    sig(u.DrawTextW, C.c_int, H, W.LPCWSTR, C.c_int, C.POINTER(W.RECT), W.UINT)
    sig(u.CreateIconIndirect, H, C.POINTER(ICONINFO))
    sig(g.CreateCompatibleDC, H, H); sig(g.SelectObject, H, H, H); sig(g.DeleteObject, W.BOOL, H); sig(g.DeleteDC, W.BOOL, H)
    sig(g.CreateDIBSection, H, H, C.POINTER(BMI), W.UINT, C.POINTER(H), H, W.DWORD)
    sig(g.CreateBitmap, H, C.c_int, C.c_int, W.UINT, W.UINT, H)
    sig(g.CreateFontW, H, *[C.c_int]*5, *[W.DWORD]*8, W.LPCWSTR)
    sig(g.SetBkMode, C.c_int, H, C.c_int); sig(g.SetTextColor, W.DWORD, H, W.DWORD)
    sig(sh.Shell_NotifyIconW, W.BOOL, W.DWORD, C.POINTER(NID))

    def make_icon(text, rgb):
        """Vẽ ô màu có một chữ màu trắng."""
        bmi = BMI(40, 32, -32, 1, 32); bits = H()
        dc = g.CreateCompatibleDC(None)
        bmp = g.CreateDIBSection(dc, C.byref(bmi), 0, C.byref(bits), None, 0)
        px = C.cast(bits, C.POINTER(C.c_uint32 * 1024)).contents
        px[:] = [rgb] * 1024
        font = g.CreateFontW(-28, 0, 0, 0, 700, 0, 0, 0, 1, 0, 0, 4, 0, "Segoe UI")
        old_bmp = g.SelectObject(dc, bmp); old_font = g.SelectObject(dc, font)
        g.SetBkMode(dc, 1); g.SetTextColor(dc, 0xFFFFFF)
        u.DrawTextW(dc, text, -1, C.byref(W.RECT(0, 0, 32, 32)), 0x25)
        g.GdiFlush()
        px[:] = [p | 0xFF000000 for p in px]
        g.SelectObject(dc, old_font); g.SelectObject(dc, old_bmp)
        mask = g.CreateBitmap(32, 32, 1, 1, C.create_string_buffer(128))
        icon = u.CreateIconIndirect(C.byref(ICONINFO(True, 0, 0, mask, bmp)))
        for obj in (bmp, mask, font): g.DeleteObject(obj)
        g.DeleteDC(dc)
        return icon

    class Tray:
        """start() phải được gọi trong luồng đang chạy vòng lặp tin nhắn."""
        def __init__(self, on_event):
            self.emit, self.nid, self.icons, self.ok = on_event, NID(), {}, False
            self.state = ('V', 0xC8202F)

        def start(self):
            inst = kr.GetModuleHandleW(None)
            restart = u.RegisterWindowMessageW("TaskbarCreated")
            def proc(hwnd, msg, wp, lp):
                if msg == 0x8001:
                    if lp == 0x202: self.emit('toggle')          # bấm chuột trái
                    elif lp == 0x203: self.emit('open')          # bấm đúp
                    elif lp == 0x205: self.menu(hwnd)            # chuột phải
                elif msg == restart: self.add()
                return u.DefWindowProcW(hwnd, msg, wp, lp)
            self.proc = PROC(proc)
            wc = WC(0, self.proc, 0, 0, inst, None, None, None, None, "DaKeyTray")
            u.RegisterClassW(C.byref(wc))
            hwnd = u.CreateWindowExW(0, "DaKeyTray", "DaKey", 0, 0, 0, 0, 0, None, None, inst, None)
            n = self.nid
            n.cbSize, n.hWnd, n.uID, n.uFlags, n.msg = C.sizeof(NID), hwnd, 1, 7, 0x8001
            self.add()

        def add(self):
            self.fill(); self.ok = bool(sh.Shell_NotifyIconW(0, C.byref(self.nid)))

        def fill(self):
            if self.state not in self.icons: self.icons[self.state] = make_icon(*self.state)
            self.nid.hIcon = self.icons[self.state]
            self.nid.tip = tx("Đa Key - đang tắt" if self.state[0] == 'E' else "Đa Key - đang bật")

        def update(self, text, rgb):
            self.state = (text, rgb)
            if self.ok: self.fill(); sh.Shell_NotifyIconW(1, C.byref(self.nid))

        def remove(self):
            if self.ok: sh.Shell_NotifyIconW(2, C.byref(self.nid))

        def menu(self, hwnd):
            m = u.CreatePopupMenu()
            for i, t in ((1, "Bật/Tắt bộ gõ"), (2, "Mở bảng điều khiển"), (3, "Kết thúc")):
                u.AppendMenuW(m, 0, i, tx(t))
            pt = W.POINT(); u.GetCursorPos(C.byref(pt)); u.SetForegroundWindow(hwnd)
            cmd = u.TrackPopupMenu(m, 0x102, pt.x, pt.y, 0, hwnd, None)
            u.DestroyMenu(m)
            if cmd: self.emit({1: 'toggle', 2: 'open', 3: 'quit'}[cmd])

    def _wav(name, freq):
        path = os.path.join(tempfile.gettempdir(), name)
        rate = 22050
        data = b''.join(struct.pack('<h', int(9000 * math.sin(2*math.pi*freq*i/rate) * math.exp(-i/(rate*0.05))))
                        for i in range(rate // 5))
        with wave.open(path, 'wb') as f:
            f.setnchannels(1); f.setsampwidth(2); f.setframerate(rate); f.writeframes(data)
        return path

    _sounds = {}
    def ting(on):
        try:
            if on not in _sounds: _sounds[on] = _wav(f"dakey_{int(on)}.wav", 1760 if on else 1175)
            winsound.PlaySound(_sounds[on], winsound.SND_FILENAME | winsound.SND_ASYNC)
        except Exception: pass

# ---------- WINDOWS: BẮT PHÍM ----------
MODES = ["Tiếng Việt (Telex)", "中文 (Pinyin)", "日本語 (Hiragana)", "日本語 (Katakana)", "한국어 (2-set)", "拼音 (Pīnyīn có dấu)"]

# ---------- MÈO MÉO ----------
CAT_COLORS = (('Cam', '#f0a04b', '#c96f28'), ('Đen', '#4a4540', '#26221f'), ('Kem', '#f7ead0', '#d9bc8c'),
              ('Xám', '#a9adb3', '#72767e'), ('Nâu', '#a9764f', '#714a2d'), ('Hồng', '#f4b6c2', '#d97f95'),
              ('Xanh', '#9cc4e4', '#5d8cb8'))

# bàn phím QWERTY của mèo: (nhãn, mã phím, độ rộng)
def _row(text, codes): return [(ch, vk, 1) for ch, vk in zip(text, codes)]
CAT_ROWS = (
    [('Esc', 27, 1)] + _row('1234567890-=', [49,50,51,52,53,54,55,56,57,48,189,187]) + [('Back', 8, 1.7)],
    [('Tab', 9, 1.5)] + _row('QWERTYUIOP', map(ord, 'QWERTYUIOP')) + _row('[]\\', [219,221,220]),
    [('Caps', 20, 1.8)] + _row('ASDFGHJKL', map(ord, 'ASDFGHJKL')) + _row(";'", [186,222]) + [('Enter', 13, 2)],
    [('Shift', 160, 2.3)] + _row('ZXCVBNM', map(ord, 'ZXCVBNM')) + _row(',./', [188,190,191]) + [('Shift', 161, 2.3)],
    [('Ctrl', 162, 1.4), ('Win', 91, 1.2), ('Alt', 164, 1.2), ('', 32, 5.6), ('Alt', 165, 1.2), ('Ctrl', 163, 1.4),
     ('←', 37, 1), ('↓', 40, 1), ('↑', 38, 1), ('→', 39, 1)],
)
CAT_KEYS = {}                                  # mã phím -> (x, y, rộng, nhãn)
for _r, _keys in enumerate(CAT_ROWS):
    _s = 4 - _r                                # xoay 180°: phím Space nằm sát mèo
    _x, _unit = 17 - _s * 1.2, (174 + _s * 2.4) / sum(k[2] for k in _keys)
    for _label, _vk, _w in _keys:
        CAT_KEYS[_vk] = (320 - _x - _w * _unit, 175 + _s * 12.4, _w * _unit, _label)
        _x += _w * _unit
CAT_ALIAS = {16: 160, 17: 162, 18: 164, 92: 91, **{96 + n: 48 + n for n in range(10)}}

def key_name(vk):
    if vk == 32: return 'Space'
    if vk in CAT_KEYS: return CAT_KEYS[vk][3]
    if 112 <= vk <= 123: return f'F{vk - 111}'
    if 96 <= vk <= 105: return str(vk - 96)
    return {46: 'Del', 45: 'Ins', 36: 'Home', 35: 'End', 33: 'PgUp', 34: 'PgDn', 16: 'Shift', 17: 'Ctrl', 18: 'Alt'}.get(vk, '')

def _mix(a, b, t):                              # pha hai màu
    return '#' + ''.join(f'{round(int(a[i:i+2], 16) * (1-t) + int(b[i:i+2], 16) * t):02x}' for i in (1, 3, 5))

def _bez(p0, p1, p2, t):
    return tuple((1-t)**2*a + 2*(1-t)*t*b + t*t*c for a, b, c in zip(p0, p1, p2))

def draw_cat(c, color, held, mx, my, click, grabbed=False, shown=0):
    """Vẽ lại mèo. held: phím đang nhấn; mx, my: vị trí chuột 0..1; click: đang bấm chuột."""
    _, fur, dark = CAT_COLORS[color % len(CAT_COLORS)]
    ink, cream, red = '#3c3832', '#fffaf0', '#e8622c'
    c.delete('all')
    def oval(x, y, rx, ry, fill, w=2): c.create_oval(x-rx, y-ry, x+rx, y+ry, fill=fill, outline=ink, width=w)
    def poly(pts, fill, w=2): c.create_polygon(pts, fill=fill, outline=ink, width=w)
    def line(pts, fill, w, smooth=False): c.create_line(pts, fill=fill, width=w, capstyle='round', smooth=smooth)
    light, shade, deep = _mix(fur, cream, .35), _mix(fur, dark, .45), _mix(dark, ink, .35)
    rnd = random.Random(7)                                             # lông giống nhau ở mọi khung hình
    def blob(pts, fill, edge=ink, w=2): c.create_polygon(pts, fill=fill, outline=edge, width=w, smooth=True)
    def coat(cx, cy, rx, ry, n, colors, size=7):                        # từng sợi lông, mọc toả ra
        for _ in range(n):
            a, r = rnd.uniform(0, 6.283), rnd.random() ** .5 * .93
            x, y = cx + rx*r*math.cos(a), cy + ry*r*math.sin(a)
            dx, dy = x - cx, y - cy + ry*.25
            k = size / (math.hypot(dx, dy) or 1)
            line((x, y, x + dx*k, y + dy*k), rnd.choice(colors), 1)
    # đuôi xù có khoang
    t0, t1, t2 = (215, 162), (300, 160), (262, 88)
    line((*t0, *t1, *t2), ink, 27, True); line((*t0, *t1, *t2), fur, 23, True)
    for i in range(1, 7):
        x, y = _bez(t0, t1, t2, i/7); x2, y2 = _bez(t0, t1, t2, i/7 + .03)
        k = 10 / (math.hypot(x2-x, y2-y) or 1); nx, ny = -(y2-y)*k, (x2-x)*k
        line((x-nx, y-ny, x+nx, y+ny), dark, 6)
    oval(262, 90, 9, 9, light, 1)
    # thân và ức lông bông
    blob((92,172, 90,138, 112,110, 160,100, 208,110, 230,138, 228,172, 160,188), fur)
    coat(160, 148, 66, 44, 150, (shade, light))
    for side in (-1, 1):                                               # vằn bên hông
        for y in (132, 146, 160): blob((160+side*68, y, 160+side*46, y+3, 160+side*65, y+8), dark, dark, 1)
    blob((126,122, 160,112, 194,122, 186,146, 176,142, 172,162, 164,152, 160,170, 156,152, 148,162, 144,142, 134,146), cream, light, 1)
    coat(160, 138, 26, 22, 45, (light, '#ffffff'), 6)
    # tai: viền, trong tai hồng, gân và chùm lông
    for side in (-1, 1):
        X = lambda x: 160 + side * x
        blob((X(66),66, X(64),30, X(57),6, X(57),6, X(34),20, X(14),38, X(30),56), fur)
        blob((X(56),56, X(55),24, X(52),16, X(52),16, X(38),28, X(27),42, X(38),52), '#e99a9a', shade, 1)
        line((X(50), 24, X(46), 44), '#c9706f', 1); line((X(46), 36, X(38), 34), '#c9706f', 1)
        for x2, y2 in ((28, 34), (26, 42), (32, 30), (30, 50)):
            line((X(48), 52, X((48+x2)/2), y2+10, X(x2), y2), cream, 1, True)
    # đầu có má lông xù
    head = []
    for x, y in ((0,28), (30,31), (55,45), (68,66), (72,84), (83,96), (68,99), (76,110), (56,112), (50,126), (26,128), (0,135)):
        head += [160+x, y]
    for i in range(len(head)-4, 0, -2): head += [320-head[i], head[i+1]]
    c.create_polygon(head, fill=fur, outline=ink, width=2)
    coat(160, 82, 68, 50, 230, (shade, light))
    # vằn chữ M trên trán và má
    line((141,56, 143,36, 152,50, 160,37, 168,50, 177,36, 179,56), dark, 4)   # chữ M
    for x in (-9, 9): line((160+x, 30, 160+x*.6, 40), dark, 3)
    for side in (-1, 1):
        for y, l in ((84, 20), (96, 24), (108, 16)):
            blob((160+side*70, y-3, 160+side*(70-l), y-1, 160+side*68, y+4), dark, dark, 1)
    # mắt: quầng sáng, tròng nhiều lớp, con ngươi dọc nhìn theo chuột
    iris = '#d9a521' if color % len(CAT_COLORS) == 1 else '#7ba23f'
    for side, x in ((-1, 132), (1, 188)):
        blob((x-20,80, x,62, x+20,80, x,95), light, light, 1)
        if held:
            line((x-12, 83, x, 73, x+12, 83), deep if color != 1 else cream, 4, True)
            for d in (-8, 0, 8): line((x+d, 76+abs(d)*.4, x+d*1.3, 70+abs(d)*.6), deep, 1)
            continue
        eye = (x-side*16,83, x-side*8,69, x+side*6,66, x+side*17,74, x+side*12,88, x-side*2,93)
        blob(eye, '#eaf0c8', deep, 3)
        ex, ey = x + (mx-.5)*6, 80 + (my-.5)*5
        oval(ex, ey, 12, 12, _mix(iris, ink, .45), 0); oval(ex, ey+1, 10, 10, iris, 0)
        oval(ex, ey+4, 7, 5, _mix(iris, '#fff37a', .5), 0)
        for a in range(0, 360, 30):
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            line((ex+4*ca, ey+4*sa, ex+9*ca, ey+9*sa), _mix(iris, ink, .25), 1)
        oval(ex, ey, 4, 10, '#14120f', 0)
        oval(ex-4, ey-5, 4, 3.5, '#ffffff', 0); oval(ex+4, ey+5, 2, 2, '#ffffff', 0)
        line((x-side*16, 83, x-side*4, 66, x+side*8, 64, x+side*19, 74), deep, 3, True)   # mí mắt
    # sống mũi, mõm, mũi, miệng
    line((154, 70, 152, 94), shade, 1); line((166, 70, 168, 94), shade, 1)
    for x in (148, 172): blob((x-17,104, x-8,94, x+10,95, x+17,108, x+6,119, x-10,118), cream, light, 1)
    blob((150,120, 160,116, 170,120, 165,129, 155,129), cream, light, 1)
    blob((152,96, 160,94, 168,96, 164,103, 160,106, 156,103), '#e27c86')
    oval(155.5, 99, 1.6, 1.2, ink, 0); oval(164.5, 99, 1.6, 1.2, ink, 0); line((155, 96.5, 162, 96), '#f6b7bd', 1)
    line((160, 105, 160, 112), ink, 2)
    line((147, 112, 153, 118, 160, 112), ink, 2, True); line((160, 112, 167, 118, 173, 112), ink, 2, True)
    # chấm ria, ria và lông mày
    for side in (-1, 1):
        for dx, dy in ((15,106), (22,104), (29,106), (17,112), (25,111)): oval(160+side*dx, dy, 1.1, 1.1, shade, 0)
        for y0, y1, y2 in ((104, 94, 92), (108, 104, 108), (112, 115, 126)):
            line((160+side*24, y0, 160+side*66, y1, 160+side*106, y2), '#8f836a', 1, True)
        for d in (0, 8, 15):
            line((160+side*(24+d), 66, 160+side*(30+d*1.4), 52, 160+side*(42+d*1.8), 46-d*.2), cream, 1, True)
    # vòng cổ, nơ và chuông
    line((122, 126, 160, 142, 198, 126), '#a8401a', 6, True)
    for side in (-1, 1):
        blob((160,137, 160+side*24,126, 160+side*27,139, 160+side*22,151, 160,140), red)
        line((160+side*7, 138, 160+side*19, 133), '#a8401a', 1); line((160+side*7, 139, 160+side*19, 145), '#a8401a', 1)
    oval(160, 138, 6, 7, '#a8401a'); oval(160, 153, 9, 9, '#f2c230')
    line((152, 153, 168, 153), '#a57d0c', 2); oval(160, 157, 2, 2, ink, 0); line((160, 157, 160, 162), ink, 1)
    oval(156.5, 149, 2, 2, '#fff6c2', 0)
    # hàm vẽ tay và bàn chân
    def arm(p0, p1, p2, wide):
        line((*p0, *p1, *p2), ink, wide+4, True); line((*p0, *p1, *p2), fur, wide, True)
        for t in (.3, .5, .7):
            x, y = _bez(p0, p1, p2, t); x2, y2 = _bez(p0, p1, p2, t+.04)
            k = (wide*.42) / (math.hypot(x2-x, y2-y) or 1); nx, ny = -(y2-y)*k, (x2-x)*k
            line((x-nx, y-ny, x+nx*.3, y+ny*.3), dark, 4)
    def paw(x, y, rx, ry):
        oval(x, y, rx, ry, light)
        for d in (-.62, 0, .62):                                       # ngón, móng
            oval(x+d*rx, y+ry*.62, rx*.3, ry*.34, cream, 1)
            line((x+d*rx, y+ry*.85, x+d*rx*1.08, y+ry*1.18), '#f6f1e6', 2)
    poly((8, 168, 312, 168, 319, 242, 1, 242), '#8f836a')              # bàn
    poly((127, 171, 307, 171, 313, 239, 121, 239), '#cfc2a3')             # bàn phím
    pressed = {CAT_ALIAS.get(vk, vk) for vk in held}
    for vk, (x, y, w, label) in CAT_KEYS.items():
        on = vk in pressed
        c.create_rectangle(x, y+2, x+w-1.5, y+11, fill='#6f6450', outline=ink)
        lift = 1.5 if on else 0
        c.create_rectangle(x, y+lift, x+w-1.5, y+9+lift, fill=red if on else '#f3ead3', outline=ink)
        c.create_text(x+(w-1.5)/2, y+4.5+lift, text=label, fill=cream if on else ink,
                      font=('Arial', -8 if len(label) < 2 else -6, 'bold'), angle=180)
    poly((18, 178, 114, 178, 118, 236, 8, 236), '#6f6450')           # lót chuột
    # tay phải cầm chuột
    px, py = 92 - mx * 56, 212 - my * 26 + (3 if click else 0)
    oval(px, py+6, 15, 19, '#f3ead3'); line((px, py+10, px, py+24), ink, 2)
    arm((115, 138), ((115+px)/2 - 14, 160), (px, py-4), 24)
    paw(px, py, 16, 12)
    # tay trái gõ đúng phím vừa nhấn
    spot = next((CAT_KEYS[CAT_ALIAS.get(v, v)] for v in reversed(held) if CAT_ALIAS.get(v, v) in CAT_KEYS), None)
    if spot: lx, ly = spot[0] + spot[2]/2, spot[1] - 3
    else: lx, ly = 220, 154
    arm((205, 138), ((205+lx)/2 + 16, (140+ly)/2 - 8), (lx, ly), 19)
    paw(lx, ly, 11, 8)
    if grabbed: oval(160, 114, 8, 9, '#a8401a')                         # há miệng la
    c.move('all', 0, 60)                                                # chừa chỗ cho bong bóng thoại
    name = key_name(shown)
    if name and not grabbed:                                            # bong bóng tròn hiện phím
        poly((62, 40, 80, 24, 102, 62), cream)
        oval(46, 30, 29, 29, cream, 3)
        c.create_text(46, 30, text=name, fill=ink, font=('Arial', -28 if len(name) < 3 else -15, 'bold'))
    if grabbed:
        poly((148, 44, 172, 44, 160, 66), cream)
        c.create_rectangle(22, 4, 298, 46, fill=cream, outline=ink, width=3)
        c.create_text(160, 25, text='Ối Dồi Ôi ! Thả em xuống !', fill=ink, font=('Segoe UI', 12, 'bold'))
    c.scale('all', 0, 0, 1.25, 1.25)                                    # phóng to cho dễ nhìn phím

# ---------- MÈO MÉO BẢN MỊN (cần Pillow) ----------
# 12 con giáp: (tên, màu lông, màu đậm, màu mõm)
ZODIAC = (('Tý', '#9d968f', '#57504a', '#e9e2d8'), ('Sửu', '#8a5a36', '#4a2c18', '#e6c3a8'), ('Dần', '#e8892a', '#241408', '#f6efe2'),
          ('Mão', '#f0a04b', '#c96f28', '#f1ebdf'), ('Thìn', '#2f9a62', '#0f5236', '#e9d58a'), ('Tỵ', '#7f9c32', '#3c5212', '#e6dfa0'),
          ('Ngọ', '#9a5426', '#33190a', '#d9b99a'), ('Mùi', '#e9e3d6', '#9a8a70', '#f7efe6'), ('Thân', '#8a5f3c', '#4c301c', '#efcaa4'),
          ('Dậu', '#e4a030', '#a3321a', '#f6d77a'), ('Tuất', '#d79a52', '#8a5424', '#f7efe0'), ('Hợi', '#eea9a4', '#c97470', '#f6bcb6'))
ALL_COATS = CAT_COLORS + tuple(z[:3] for z in ZODIAC)

class CatArt:
    tet = False
    S, W, H = 2, 400, 382                              # vẽ 2x cho nhẹ máy
    ox = oy = 0                                       # gốc của mảnh đang vẽ

    def __init__(self):
        from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
        self.I, self.D, self.F, self.T, self.C = Image, ImageDraw, ImageFilter, ImageFont, ImageChops
        self.cache = {}

    def font(self, size):
        for name in ('arialbd.ttf', 'DejaVuSans-Bold.ttf'):
            try: return self.T.truetype(name, size)
            except OSError: pass
        return self.T.load_default()

    def new(self): return self.I.new('RGBA', (self.W*self.S, self.H*self.S))
    def p(self, pts): return [((x-self.ox)*self.S, (y-self.oy)*self.S) for x, y in pts]

    def smooth(self, pts, n=10):                      # đường cong Catmull-Rom khép kín
        out = []
        for i in range(len(pts)):
            a, b, c, d = [pts[(i+k-1) % len(pts)] for k in range(4)]
            for j in range(n):
                t = j / n
                out.append(tuple(.5*(2*b[k] + (c[k]-a[k])*t + (2*a[k]-5*b[k]+4*c[k]-d[k])*t*t + (3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in (0, 1)))
        return out

    def mask(self, shape):
        m = self.I.new('L', (self.W*self.S, self.H*self.S))
        self.D.Draw(m).polygon(self.p(shape), fill=255)
        return m

    def oval_mask(self, x, y, rx, ry):
        m = self.I.new('L', (self.W*self.S, self.H*self.S))
        self.D.Draw(m).ellipse(self.p([(x-rx, y-ry), (x+rx, y+ry)]), fill=255)
        return m

    def fill(self, im, mask, color, alpha=1.0, blur=0, clip=None):
        if blur: mask = mask.filter(self.F.GaussianBlur(blur*self.S))
        if clip is not None: mask = self.C.multiply(mask, clip)
        if alpha < 1: mask = mask.point(lambda v: int(v*alpha))
        box = mask.getbbox()
        if not box: return
        mask = mask.crop(box)
        layer = self.I.new('RGBA', mask.size, color); layer.putalpha(mask)
        im.alpha_composite(layer, box[:2])

    def soft(self, im, x, y, rx, ry, color, alpha, blur, clip):
        self.fill(im, self.oval_mask(x, y, rx, ry), color, alpha, blur, clip)

    def part(self, im, shape, top, bottom, edge):     # một mảng có viền và chuyển màu
        m = self.mask(shape)
        box = m.getbbox()
        big = self.I.new('L', m.size); d = self.D.Draw(big)
        d.line(self.p(shape + shape[:2]), fill=255, width=int(3.6*self.S), joint='curve')
        self.fill(im, big, edge)
        g = self.I.linear_gradient('L').resize((m.width, max(1, box[3]-box[1])))
        ramp = self.I.new('L', m.size, 255); ramp.paste(g, (0, box[1]))
        ramp.paste(0, (0, 0, m.width, box[1]))
        layer = self.I.composite(self.I.new('RGB', m.size, bottom), self.I.new('RGB', m.size, top), ramp).convert('RGBA')
        layer.putalpha(m); im.alpha_composite(layer)
        return m

    def stroke(self, im, pts, color, w, clip=None, blur=0, taper=False):
        S, pad = self.S, w/2 + blur*3 + 2             # chỉ vẽ vùng bao quanh nét cho nhanh
        x0, y0 = [max(0, int((min(q[i] for q in pts) - o - pad)*S)) for i, o in ((0, self.ox), (1, self.oy))]
        x1, y1 = [min(n, int((max(q[i] for q in pts) - o + pad)*S) + 1) for i, o, n in ((0, self.ox, im.width), (1, self.oy, im.height))]
        if x1 <= x0 or y1 <= y0: return
        m = self.I.new('L', (x1-x0, y1-y0)); d = self.D.Draw(m)
        for i, (x, y) in enumerate(pts):
            r = w/2 * ((1 - abs(2*i/(len(pts)-1) - 1)*.85) if taper else 1) * S
            cx, cy = (x-self.ox)*S - x0, (y-self.oy)*S - y0
            d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=255)
        if blur: m = m.filter(self.F.GaussianBlur(blur*S))
        if clip is not None: m = self.C.multiply(m, clip.crop((x0, y0, x1, y1)))
        layer = self.I.new('RGBA', m.size, color); layer.putalpha(m)
        im.alpha_composite(layer, (x0, y0))

    def curve(self, a, b, c, n=60): return [_bez(a, b, c, i/n) for i in range(n+1)]

    def fur(self, col, mask, flow, n, length, seed=1, fluff=1.0):
        """Phủ lông từng sợi: màu lấy từ bản đồ màu, sáng từ trên bên trái."""
        S, rnd = self.S, random.Random(seed)
        soft = mask.filter(self.F.GaussianBlur(13*S))
        moved = self.C.offset(soft, 12*S, 16*S)
        box = mask.getbbox()
        layer = self.I.new('RGBA', mask.size); d = self.D.Draw(layer)
        layer.paste(col, (0, 0), mask.filter(self.F.MinFilter(9)))
        cp, mp, sp, op = col.load(), mask.load(), soft.load(), moved.load()
        done, n = 0, n * 9 // 20                       # bớt số sợi lông
        while done < n:
            x, y = rnd.randrange(box[0], box[2]), rnd.randrange(box[1], box[3])
            if mp[x, y] < 128: continue
            done += 1
            light = .55 + .45*sp[x, y]/255 + (sp[x, y] - op[x, y])/255*.55 + rnd.uniform(-.13, .15)
            rgb = tuple(min(255, int(v*light + max(0, light-1)*90)) for v in cp[x, y][:3])
            a = math.atan2(y/S - flow[1], x/S - flow[0]) + rnd.uniform(-.28, .28)
            ln = length*S*rnd.uniform(.5, 1.25) * (fluff if sp[x, y] < 170 else 1)
            mid = (x + math.cos(a)*ln*.55, y + math.sin(a)*ln*.55 + ln*.08)
            end = (x + math.cos(a)*ln, y + math.sin(a)*ln + ln*.3)
            d.line((x, y, *mid), fill=rgb + (255,), width=3 if S > 2 else 2)
            d.line((*mid, *end), fill=rgb + (235,), width=1)
        return layer

    def colors(self, color, patches):                  # bản đồ màu: nền, vằn, mảng trắng
        im = self.I.new('RGBA', (self.W*self.S, self.H*self.S), color)
        for shape, c, blur in patches:
            m = self.mask(self.smooth(shape, 6)).filter(self.F.GaussianBlur(blur*self.S))
            im.paste(self.I.new('RGBA', im.size, c), (0, 0), m)
        return im

    def cloth(self, im, shape, color='#b8121b'):       # mảng vải đỏ: khối, nếp, sợi dệt
        m = self.mask(shape); box = m.getbbox()
        self.fill(im, m, color)
        cx, cy, w, h = [v/self.S for v in ((box[0]+box[2])/2, (box[1]+box[3])/2, box[2]-box[0], box[3]-box[1])]
        cx, cy = cx + self.ox, cy + self.oy
        self.soft(im, cx-w*.22, cy-h*.2, w*.2, h*.3, '#ff5a4a', .55, 9, m)
        self.soft(im, cx+w*.46, cy+h*.1, w*.16, h*.6, '#3d0006', .8, 8, m)
        self.soft(im, cx-w*.5, cy+h*.2, w*.1, h*.5, '#3d0006', .6, 7, m)
        rnd = random.Random(int(w*h))
        for _ in range(int(w*h/22)):
            x, y = cx + rnd.uniform(-w/2, w/2), cy + rnd.uniform(-h/2, h/2)
            self.stroke(im, [(x, y), (x+1, y), (x+2, y)], rnd.choice(('#d52a2c', '#8e0a12')), .8, m)
        return m

    def blossom(self, im, x, y, r, center='#b3540f', petal='#ffd21f', clip=None):
        for k in range(5):
            a = math.radians(k*72 - 90)
            self.soft(im, x + r*.62*math.cos(a), y + r*.62*math.sin(a), r*.52, r*.52, petal, 1, .35, clip)
        self.soft(im, x, y, r*.3, r*.3, center, 1, .3, clip)

    def outfit(self, im):
        gold, dark_gold = '#f3c64a', '#9a6b10'
        # cành mai bên trái
        for a, b, c, w in (((44,282), (30,226), (70,168), 5), ((38,240), (22,226), (20,200), 3), ((45,214), (66,214), (86,192), 2.5)):
            self.stroke(im, self.curve(a, b, c, 120), '#4a2c14', w)
        for x, y, r in ((70,168,10), (54,188,8), (20,200,9), (30,224,8), (86,192,9), (64,212,7), (34,256,9), (56,158,6)):
            self.blossom(im, x, y, r)
        # áo dài
        ao = self.smooth([(120,302), (118,258), (140,224), (170,212), (200,226), (230,212), (260,224), (282,258), (280,302), (200,310)], 8)
        m = self.cloth(im, ao)
        for a, b, c in (((150,238),(158,262),(150,296)), ((252,240),(240,268),(252,296))):
            self.stroke(im, self.curve(a, b, c), '#5c0008', 4, m, 2, True)
        for x, y in ((150,258), (178,276), (226,268), (252,254), (208,292), (140,284), (262,284)):
            for k in range(0, 360, 45):
                ca, sa = math.cos(math.radians(k)), math.sin(math.radians(k))
                self.soft(im, x+8*ca, y+8*sa, 1.5, 1.5, gold, .95, .2, m)
            self.blossom(im, x, y, 5, dark_gold, gold, m)
        self.soft(im, 200, 220, 68, 15, '#240004', .7, 7, m)
        # cổ đứng, nẹp chéo, nút
        collar = self.curve((156,212), (200,238), (244,212))
        for color, w in ((dark_gold, 15), ('#a50e18', 11), (gold, 2)):
            self.stroke(im, collar, color, w)
        placket = self.curve((200,226), (236,232), (262,266))
        self.stroke(im, placket, dark_gold, 4); self.stroke(im, placket, gold, 1.8)
        for x, y in ((201,226), (231,235), (252,253)):
            self.soft(im, x+1, y+2, 4.5, 4.5, '#3d0006', .7, 1, None)
            self.soft(im, x, y, 4, 4, gold, 1, .3, None)
            self.soft(im, x-1.2, y-1.4, 1.5, 1.2, '#fff6cc', 1, .3, None)
        # khăn đóng: các nếp quấn chồng lên nhau
        khan = self.smooth([(142,104), (140,84), (158,62), (200,54), (242,62), (260,84), (258,104), (232,98), (200,96), (168,98)], 8)
        self.soft(im, 200, 104, 60, 9, '#2a1206', .6, 5, None)
        km = self.cloth(im, khan, '#a80f18')
        for k in range(4):
            fold = self.curve((138, 101-k*10), (200, 76-k*12), (262, 101-k*10), 140)
            self.stroke(im, [(x, y+3) for x, y in fold], '#4a0008', 3.5, km, 1)
            self.stroke(im, fold, '#e8454a', 1.6, km, .4)
        self.stroke(im, self.curve((142,101), (200,90), (258,101), 140), gold, 2.4, km)
        self.blossom(im, 200, 76, 10, '#c2410c', gold)
        # bao lì xì
        bag = [(330,228), (372,236), (360,296), (318,288)]
        self.fill(im, self.mask([(x+4, y+5) for x, y in bag]), '#1a0804', .45, 3)
        bm = self.cloth(im, bag, '#d0161d')
        self.stroke(im, self.curve((330,229), (346,256), (371,237)), gold, 2, bm)
        self.blossom(im, 344, 268, 12, dark_gold, gold, bm)

    def shape(self, im, pts, color, edge=None):        # mảng trơn có bóng khối
        m = self.mask(self.smooth(pts, 8)); box = m.getbbox(); S = self.S
        self.fill(im, m, color)
        x, y, w, h = box[0]/S, box[1]/S, (box[2]-box[0])/S, (box[3]-box[1])/S
        self.soft(im, x+w*.3, y+h*.25, w*.22, h*.2, '#fff4e0', .45, 5, m)
        self.soft(im, x+w*.75, y+h*.85, w*.4, h*.3, '#1a0a04', .45, 6, m)
        if edge: self.stroke(im, self.smooth(pts, 30) + [pts[0]], edge, 1.4)
        return m

    def animal(self, z, tet):
        name, fur, dark, muz = ZODIAC[z]
        im = self.new(); scaly = name in ('Thìn', 'Tỵ')
        M = lambda pts: self.mask(self.smooth(pts, 8))
        X = lambda s, pts: [(200 + s*x, y) for x, y in pts]
        line = lambda a, b, c, col, w, **k: self.stroke(im, self.curve(a, b, c, 110), col, w, **k)
        def coat(m, patches, flow, n, length):
            col = self.colors(fur, patches)
            if not scaly:
                im.alpha_composite(self.fur(col, m, flow, n, length, z+2, 1.5)); return
            im.paste(col, (0, 0), m); b = m.getbbox(); S = self.S; d = self.D.Draw(im)
            for row, y in enumerate(range(b[1], b[3], 7*S)):      # vảy xếp lớp
                for x in range(b[0] + (row % 2)*5*S, b[2], 10*S):
                    if m.getpixel((x, y)): d.arc((x-5*S, y-6*S, x+5*S, y+5*S), 20, 160, fill=dark, width=S+1)
            self.soft(im, flow[0]-30, flow[1]-60, 45, 40, '#eaffd0', .35, 14, m)
        # đuôi
        if name == 'Tý': line((265,285), (390,280), (335,180), '#d99a94', 7)
        elif name in ('Sửu', 'Ngọ'):
            if name == 'Sửu': line((265,285), (370,270), (345,200), fur, 8)
            for i in range(14): line((345 if name == 'Sửu' else 270, 200 if name == 'Sửu' else 240), (385-i*2, 210+i*3), (335+i*4, 245+i*4), dark, 3, taper=True)
        elif name == 'Dậu':
            for i, c in enumerate(('#1f5a46', '#a3321a', '#27406e', '#d9791a', '#1f5a46')):
                line((262,280), (392-i*4, 130+i*28), (385-i*6, 235+i*10), c, 13, taper=True)
        elif name == 'Hợi': line((275,262), (350,215), (330,250), dark, 6); line((330,250), (312,275), (345,268), dark, 5)
        elif name != 'Mùi':
            tail = self.curve((262,284), (385,278) if name != 'Thân' else (400,270), (340,180) if name != 'Thân' else (310,210), 100)
            self.stroke(im, tail, fur, 22 if name != 'Tỵ' else 30)
            if name == 'Dần':
                for x, y in tail[20::16]: self.soft(im, x, y, 11, 5, dark, 1, 1, None)
            if name == 'Thìn':
                for x, y in tail[12::12]: self.shape(im, [(x-2,y-8), (x+22,y-20), (x+8,y+4)], '#e8a21c')
        # bờm, sừng, tai (vẽ sau đầu)
        if name in ('Ngọ', 'Thìn'):
            for i in range(26):
                for s in (-1, 1): line((200+s*30, 80), (200+s*(85+i), 90+i*4), (200+s*(70+i*1.5), 120+i*6), dark if name == 'Ngọ' else ('#e8641c' if i % 2 else '#f3b52c'), 7, taper=True)
        for s in (-1, 1):
            if name == 'Sửu': line((200+s*45,92), (200+s*112,84), (200+s*100,36), '#e8dcc0', 17); line((200+s*100,50), (200+s*104,44), (200+s*100,34), '#6a5a48', 9)
            if name == 'Mùi':
                line((200+s*36,94), (200+s*92,14), (200+s*124,96), '#b89a68', 19); line((200+s*124,96), (200+s*128,142), (200+s*96,128), '#b89a68', 12)
                for i in range(6): line((200+s*(48+i*11), 58+i*2), (200+s*(54+i*11), 66+i*3), (200+s*(52+i*11), 78+i*4), '#7c6440', 2)
            if name == 'Thìn':
                line((200+s*40,96), (200+s*48,40), (200+s*88,18), '#f0d080', 12); line((200+s*50,60), (200+s*78,62), (200+s*92,48), '#f0d080', 7)
        for s in (-1, 1):
            if name in ('Tý', 'Thân'):
                x, y, r = (68, 92, 36) if name == 'Tý' else (90, 152, 24)
                coat(self.oval_mask(200+s*x, y, r, r), [], (200+s*x, y), 1200, 5)
                self.soft(im, 200+s*x, y, r*.65, r*.65, '#e8a8a0' if name == 'Tý' else muz, 1, 2, None)
            elif name == 'Dần':
                coat(self.oval_mask(200+s*62, 88, 25, 27), [], (200, 150), 900, 6); self.soft(im, 200+s*62, 92, 12, 14, '#f3e6d8', 1, 3, None)
            elif name in ('Sửu', 'Mùi', 'Hợi', 'Ngọ', 'Thìn'):
                pts = {'Ngọ': [(34,100), (48,44), (64,34), (72,62), (66,110)], 'Hợi': [(36,100), (70,56), (98,60), (90,100), (70,124)]}.get(name, [(60,120), (100,104), (136,112), (116,136), (72,142)])
                coat(M(X(s, pts)), [], (200, 130), 900, 6)
                self.soft(im, 200+s*sum(p[0] for p in pts)/5, sum(p[1] for p in pts)/5, 11, 11, '#d98c84', .85, 4, None)
        # thân
        bm = M([(122,300), (118,250), (142,208), (200,192), (258,208), (282,250), (278,300), (200,312)])
        belly = [([(170,214), (230,214), (228,264), (200,300), (172,264)], muz, 6)]
        coat(bm, belly, (200, 190), 6500, 11 if name in ('Dậu', 'Mùi') else 8)
        if name == 'Dần':
            for s in (-1, 1):
                for y in (232, 256, 278): line((200+s*86,y-6), (200+s*62,y), (200+s*42,y+10), dark, 9, clip=bm, taper=True)
        self.soft(im, 200, 220, 72, 20, '#1a0f08', .55, 9, bm)
        # đầu
        w = {'Ngọ': .88, 'Tỵ': .85, 'Dậu': .8, 'Hợi': 1.04}.get(name, 1)
        half = [(0,86), (40,90), (68,108), (80,140), (78,176), (62,198), (36,214), (0,220)]
        hm = M([(200+x*w, y) for x, y in half] + [(200-x*w, y) for x, y in half[-2:0:-1]])
        face = []
        if name == 'Thân': face = [(X(s, [(0,126), (30,116), (56,140), (44,182), (0,216)]), muz, 2) for s in (-1, 1)]
        if name in ('Dần', 'Tuất'): face = [(X(s, [(0,168), (24,162), (56,186), (36,212), (0,222)]), muz, 4) for s in (-1, 1)]
        if name == 'Tuất': face.append(([(196,90), (204,90), (214,170), (186,170)], muz, 3))
        coat(hm, face, (200, 174), 9000, 11 if name == 'Mùi' else 6.5)
        if name == 'Dần':
            for a, b, c in (((200,90),(200,104),(200,120)), ((174,94),(184,104),(192,114)), ((226,94),(216,104),(208,114))): line(a, b, c, dark, 7, taper=True)
            line((184,122), (200,116), (216,122), dark, 5, taper=True)
            for s in (-1, 1):
                for y in (150, 166, 182): line((200+s*82,y-4), (200+s*66,y), (200+s*50,y+6), dark, 6, taper=True)
        if name == 'Tuất':
            for s in (-1, 1): coat(M(X(s, [(46,96), (78,92), (100,130), (104,188), (82,196), (66,150)])), [(X(s, [(40,80), (120,80), (120,210), (40,210)]), dark, 1)], (200+s*60, 90), 1500, 7)
        for s in (-1, 1): self.soft(im, 200+s*40, 150, 26, 19, '#2a1408', .4, 5, hm)
        # mõm, mỏ, mũi
        if name == 'Dậu':
            for x, r in ((176, 13), (200, 18), (224, 13)): self.shape(im, [(x-r,90), (x-r*.7,50-r), (x+r*.7,50-r), (x+r,90)], '#d8251c')
            self.shape(im, [(172,170), (200,160), (228,170), (210,196), (200,204), (190,196)], '#f5b21e', '#8a5a08')
            line((176,174), (200,188), (224,174), '#8a5a08', 2)
            for s in (-1, 1): self.shape(im, [(200+s*2,202), (200+s*16,212), (200+s*10,232), (200+s*1,220)], '#d8251c')
        else:
            big = name in ('Sửu', 'Ngọ', 'Hợi', 'Thìn')
            mw, top = (44, 168) if big else (28, 172)
            if name != 'Tỵ':
                self.shape(im, [(200-mw,top+20), (200-mw*.6,top), (200+mw*.6,top), (200+mw,top+20), (200+mw*.6,216), (200-mw*.6,216)], muz)
            if name == 'Hợi': self.shape(im, [(172,172), (200,162), (228,172), (228,192), (200,202), (172,192)], '#f08f8c', '#a4504e')
            elif name not in ('Tỵ', 'Thìn', 'Ngọ', 'Sửu'):
                self.shape(im, [(188,172), (212,172), (206,183), (200,186), (194,183)], '#d9777a' if name in ('Tý', 'Dần') else '#2c1c16')
            for s in (-1, 1):
                if name != 'Dậu': self.soft(im, 200+s*(mw*.4 if big else 5), 182 if big else 176, 4.5 if big else 2.2, 5.5 if big else 1.6, '#2a120c', .95, .6, None)
            line((200-mw*.55,198), (200,212), (200+mw*.55,198), '#4a2418', 2)
            if name == 'Tỵ': line((200,206), (200,220), (200,230), '#d81e3a', 4); line((200,228), (196,232), (190,240), '#d81e3a', 2.5); line((200,228), (204,232), (210,240), '#d81e3a', 2.5)
            if name in ('Tý', 'Dần'):
                if name == 'Tý': self.shape(im, [(193,203), (207,203), (206,218), (194,218)], '#fffdf2', '#8a8070')
                for s in (-1, 1):
                    for k in range(4): line((200+s*22,184+k*4), (200+s*70,168+k*8), (200+s*(112+k*4),164+k*14), '#fbf8f1', 1.1, taper=True)
            if name == 'Thìn':
                for s in (-1, 1): line((200+s*30,180), (200+s*110,140), (200+s*126,214), '#f3c64a', 4, taper=True)
            if name == 'Mùi':
                for i in range(12): line((184+i*3,214), (186+i*2.6,232), (196+i, 252-abs(i-6)*3), '#f2ede0', 3, taper=True)
        if name == 'Sửu': line((180,205), (200,240), (220,205), '#e3b23c', 5)
        if tet: self.outfit(im)
        self.desk(im)
        return im.resize((self.W, self.H), self.I.LANCZOS)

    def body(self, color, tet=False):
        _, fur, dark = ALL_COATS[color]
        base, stripe = _mix(fur, '#8a7560', .22), _mix(dark, '#241a12', .35)
        pale, white = _mix(base, '#f4ead8', .55), '#f1ebdf'
        im = self.new()
        M = lambda pts: self.mask(self.smooth(pts, 8))
        def X(side, pts): return [(200 + side*x, y) for x, y in pts]
        # đuôi
        tail = self.curve((262, 284), (380, 276), (340, 178), 60)
        tm = self.new().getchannel('A'); d = self.D.Draw(tm)
        for i, (x, y) in enumerate(tail):
            r = 17 - i/12
            d.ellipse(self.p([(x-r, y-r), (x+r, y+r)]), fill=255)
        tc = self.colors(base, [([(x-22, y-4), (x, y-7), (x+22, y+2), (x, y+5)], stripe, 2) for x, y in tail[9::11]])
        im.alpha_composite(self.fur(tc, tm, (262, 300), 3500, 10, 2, 1.6))
        # thân và ức
        bm = M([(122,300), (118,250), (142,208), (200,192), (258,208), (282,250), (278,300), (200,312)])
        patches = [([(168,212), (232,212), (226,262), (200,300), (174,262)], white, 7)]
        for side in (-1, 1):
            for y in (232, 254, 276):
                patches.append((X(side, [(90,y-6), (64,y), (40,y+12), (62,y+9), (90,y+6)]), stripe, 2.5))
        im.alpha_composite(self.fur(self.colors(base, patches), bm, (200, 190), 9000, 10, 3, 1.5))
        self.soft(im, 200, 220, 72, 20, '#1a0f08', .6, 9, bm)
        # tai
        for side in (-1, 1):
            em = M(X(side, [(80,152), (82,96), (72,50), (66,50), (44,72), (18,102), (46,134)]))
            im.alpha_composite(self.fur(self.colors(base, []), em, (200+side*40, 160), 1500, 7, 4))
            inner = M(X(side, [(68,128), (71,94), (67,68), (50,86), (36,104), (50,124)]))
            self.fill(im, inner, '#c98a84', 1, 2.5)
            self.soft(im, 200+side*60, 100, 11, 32, '#5a2a28', .75, 7, inner)
            for k, (x, y) in enumerate(((30,92), (26,104), (36,84), (32,116), (40,76), (28,98))):
                self.stroke(im, self.curve((200+side*66, 126-k*2), (200+side*52, y+10), (200+side*x, y), 40), '#f3ede2', .8, taper=True)
        # đầu
        half = [(0,88), (36,91), (64,106), (78,132), (82,156), (88,176), (70,196), (42,212), (0,220)]
        hm = M([(200+x, y) for x, y in half] + [(200-x, y) for x, y in half[-2:0:-1]])
        patches = []
        for side in (-1, 1):
            patches += [(X(side, [(6,128), (18,106), (46,92), (34,112), (16,128)]), stripe, 2),
                        (X(side, [(26,94), (32,108), (30,124), (22,108)]), stripe, 2),
                        (X(side, [(58,162), (96,152), (96,160), (60,170)]), stripe, 2.5),
                        (X(side, [(54,178), (94,178), (92,188), (56,185)]), stripe, 2.5),
                        (X(side, [(22,140), (42,130), (64,140), (62,158), (40,166), (22,158)]), pale, 6),
                        (X(side, [(0,178), (18,174), (40,188), (32,208), (0,222)]), white, 5)]
        patches += [([(196,88), (204,88), (202,128), (198,128)], stripe, 2), ([(190,126), (210,126), (214,176), (186,176)], pale, 6)]
        im.alpha_composite(self.fur(self.colors(base, patches), hm, (200, 174), 14000, 7.5, 5, 1.9))
        for side in (-1, 1):                                   # hốc mắt
            self.soft(im, 200+side*38, 149, 23, 17, '#3a2415', .55, 5, hm)
        self.soft(im, 200, 172, 10, 20, '#fff6e8', .18, 7, hm)
        # mũi, miệng, ria
        nose = self.mask(self.smooth([(189,171), (200,168), (211,171), (205,180), (200,183), (195,180)], 8))
        self.soft(im, 200, 176, 15, 11, '#4a2c22', .4, 3, None)
        self.fill(im, nose, '#b96a68', 1, .5)
        self.soft(im, 200, 180, 10, 5, '#6e3436', .8, 2, nose)
        self.soft(im, 196, 172, 4, 1.8, '#ffe9e4', .75, .8, nose)
        for x in (192.5, 207.5): self.soft(im, x, 174.5, 2.4, 1.6, '#3a1a18', .95, .5, None)
        for a, b, c in (((200,183),(200,188),(200,192)), ((200,192),(192,201),(182,195)), ((200,192),(208,201),(218,195))):
            self.stroke(im, self.curve(a, b, c, 40), '#4a2a22', 1.5, taper=False)
        rnd = random.Random(11)
        for side in (-1, 1):
            for row, y in enumerate((183, 189, 195)):
                for x in (14, 22, 30): self.soft(im, 200+side*(x+row*2), y, 1, 1, '#4a3224', .85, .2, None)
            for k in range(9):
                y = 181 + k*2.2; end = (200+side*rnd.uniform(108, 142), 150 + k*9 + rnd.uniform(-5, 5))
                self.stroke(im, self.curve((200+side*(18+k % 3*7), y), (200+side*72, y-20+k*2), end, 120), '#fbf8f1', 1.15, taper=True)
            for k in range(5):
                self.stroke(im, self.curve((200+side*(28+k*6), 130), (200+side*(36+k*8), 108), (200+side*(52+k*12), 98+k*3), 70), '#fbf8f1', .9, taper=True)
        if tet: self.outfit(im)
        self.desk(im)
        return im.resize((self.W, self.H), self.I.LANCZOS)

    def desk(self, im):
        d = self.D.Draw(im)
        def box(x0, y0, x1, y1, r, fill, edge=None, w=1.2):
            d.rounded_rectangle(self.p([(x0, y0), (x1, y1)]), r*self.S, fill=fill, outline=edge, width=int(w*self.S))
        box(4, 282, 396, 380, 16, '#5e4a36', '#2e2318', 2); box(4, 278, 396, 372, 16, '#a8835c', '#2e2318', 2)
        for y in (290, 318, 346, 364): self.stroke(im, self.curve((14, y), (200, y+7), (386, y-2), 500), '#98744f', 1.4)
        grain = random.Random(5)
        for _ in range(160):
            x, y, n = grain.uniform(10, 340), grain.uniform(284, 368), grain.uniform(15, 50)
            self.stroke(im, self.curve((x, y), (x+n/2, y+grain.uniform(-2, 2)), (x+n, y), 60), grain.choice(('#8f6a47', '#bd9870', '#99754f')), .8, taper=True)
        self.soft(im, 200, 286, 88, 9, '#1a0f08', .55, 6, None)
        self.soft(im, 268, 372, 126, 6, '#1a0f08', .45, 4, None)
        box(14, 296, 130, 366, 14, '#4b4036', '#2e2318')
        box(142, 290, 390, 372, 9, '#8f836a', '#2e2318', 1.6); box(142, 288, 390, 366, 9, '#d8ccae', '#2e2318', 1.6)

    def key(self, label, w, down):                    # một phím, chữ quay về phía mèo
        k = (label, round(w*self.S), down)
        if k not in self.cache:
            S = self.S; W, H = max(4, round(w*S) - 3), round(13.6*S)
            im = self.I.new('RGBA', (W, H)); d = self.D.Draw(im); lift = 2*S if down else 0
            d.rounded_rectangle((0, 2*S, W-1, H-1), 3*S, fill='#6f6450', outline='#2e2318', width=S)
            d.rounded_rectangle((0, lift, W-1, H-3*S+lift), 3*S, fill='#e8622c' if down else '#efe5c9', outline='#2e2318', width=S)
            d.rounded_rectangle((2*S, lift+S, W-2*S, H-5*S+lift), 2*S, fill='#ff8448' if down else '#fffaf0')
            if label:
                t = self.I.new('RGBA', (W, H))
                self.D.Draw(t).text((W/2, H/2 - 2*S + lift), label, font=self.font(int((8 if len(label) < 2 else 5.6)*S)), fill='#3c3832', anchor='mm')
                cy = H/2 - 2*S + lift
                crop = t.crop((0, int(cy-5*S), W, int(cy+5*S))).rotate(180)
                im.alpha_composite(crop, (0, int(cy-5*S)))
            self.cache[k] = im
        return self.cache[k]

    def keyspot(self, vk):                            # vị trí phím trên khung 400x382
        x, y, w, _ = CAT_KEYS[vk]
        return 146 + (x - 120)*1.25, 293 + (y - 175)*1.16, w*1.25

    def eye(self, color, side, dx, dy):
        k = ('eye', color, side, dx, dy)
        if k not in self.cache:
            iris = '#c99316' if color == 1 else '#4f8a86' if color == 6 else '#93962f'
            x, y = 200 + side*40, 150
            self.ox, self.oy, self.W, self.H = x - 36, y - 30, 72, 58   # chỉ vẽ vùng quanh mắt
            im = self.new()
            X = lambda a: x + side*a
            lid = self.smooth([(X(-21),y+6), (X(-12),y-10), (X(3),y-14), (X(15),y-11), (X(22),y-4), (X(13),y+10), (X(-2),y+14), (X(-14),y+12)], 10)
            if color >= len(CAT_COLORS): iris = '#6a3a14'
            m = self.part(im, lid, '#c8c27a', '#a9a655', '#2a1a10')
            ix, iy = x + dx*5, y + dy*4
            self.fill(im, self.oval_mask(ix, iy, 18, 18), _mix(iris, '#101008', .6), 1, 0, m)
            self.fill(im, self.oval_mask(ix, iy, 16.5, 16.5), iris, 1, .6, m)
            self.soft(im, ix, iy+8, 12, 8, '#fff7a8', .85, 3.5, m)
            for a in range(0, 360, 12):
                ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
                self.stroke(im, self.curve((ix+7*ca, iy+7*sa), (ix+11*ca, iy+11*sa), (ix+15*ca, iy+15*sa), 16), _mix(iris, '#101008', .3), .9, m, 0, True)
            self.fill(im, self.oval_mask(ix, iy, *((5.5, 14) if color < len(CAT_COLORS) or color - len(CAT_COLORS) in (2, 4, 5) else (10, 11))), '#0d0b08', 1, .4, m)
            self.soft(im, x, y-19, 26, 9, '#1c1410', .55, 4, m)
            self.fill(im, self.oval_mask(ix-5, iy-5, 3, 2.6), '#ffffff', 1, .3, m)
            self.fill(im, self.oval_mask(ix+6, iy+7, 2.6, 2.6), '#ffffff', .95, .3, m)
            self.stroke(im, self.curve((X(-21),y+7), (X(-3),y-19), (X(22),y-6)), '#2a1a10', 2.6)
            self.cache[k] = im.resize((self.W, self.H), self.I.LANCZOS), (self.ox, self.oy)
            del self.ox, self.oy, self.W, self.H
        return self.cache[k]

    def tuft(self, color, size, kind, angle=0, v=0):   # chùm sợi lông xuôi theo một hướng
        key = ('tuft', color, size, kind, angle, v)
        if key not in self.cache:
            if angle:
                self.cache[key] = self.tuft(color, size, kind, 0, v).rotate(-angle, self.I.BICUBIC)
            else:
                _, fur, dark = ALL_COATS[color]
                base = _mix(fur, '#8a7560', .22)
                rgb = {0: base, 1: _mix(dark, '#241a12', .35), 2: _mix(base, '#f4ead8', .7)}[kind]
                S, side = self.S, size + 14
                t = self.I.new('RGBA', (side*S, side*S)); d = self.D.Draw(t); rnd = random.Random(size*7 + kind + v*31)
                for _ in range(size*size//3):
                    a, r = rnd.uniform(0, 6.283), rnd.random()**.5 * size/2
                    x, y = (side/2 + r*math.cos(a))*S, (side/2 + r*math.sin(a))*S
                    g, ln, j = rnd.uniform(.8, 1.18), rnd.uniform(4, 9)*S, rnd.uniform(-.25, .25)
                    col = tuple(min(255, int(int(rgb[i:i+2], 16)*g)) for i in (1, 3, 5))
                    d.line((x - ln*.4, y, x + ln*.6*math.cos(j), y + ln*.6*math.sin(j)), fill=col + (255,), width=2)
                self.cache[key] = t.resize((side, side), self.I.LANCZOS)
        return self.cache[key]

    def arm(self, im, color, a, b, c, wide, paw):
        px, py = c; rx, ry = paw[0]*1.25, paw[1]*1.25
        pad = wide + 30
        x0 = int(min(a[0], b[0], px) - pad); y0 = int(min(a[1], b[1], py) - pad)
        t = self.I.new('RGBA', (int(max(a[0], b[0], px) + pad) - x0, int(max(a[1], b[1], py) + pad) - y0))
        def stamp(layer, x, y, s): layer.alpha_composite(s, (max(0, int(x - x0 - s.width/2)), max(0, int(y - y0 - s.height/2))))
        pts = self.curve(a, b, c, 30)
        for i, (x, y) in enumerate(pts):
            p, q = pts[max(0, i-1)], pts[min(30, i+1)]
            ang = round(math.degrees(math.atan2(q[1]-p[1], q[0]-p[0])) / 15) * 15 % 360
            size = int(wide*(1.2 - .45*i/30))                 # bắp to, cổ tay thon
            stamp(t, x, y, self.tuft(color, size, 1 if i % 8 in (4, 5) and i < 25 else 0, ang, i % 3))
        if self.tet:                                   # tay áo đỏ, cổ tay viền vàng
            self.ox, self.oy, size = x0, y0, (self.W, self.H)
            self.W, self.H = t.size
            self.S = S = 2; big = self.I.new('RGBA', (self.W*S, self.H*S))   # 2x cho nhẹ máy
            sleeve = pts[:20]
            self.stroke(big, sleeve, '#5c0008', wide+6)
            self.stroke(big, [(x-2, y-2) for x, y in sleeve], '#b8121b', wide+1)
            self.stroke(big, [(x-5, y-6) for x, y in sleeve[:16]], '#d62b2b', wide*.3)
            (ax, ay), (bx, by) = pts[19], pts[21]
            k = (wide/2+3) / (math.hypot(bx-ax, by-ay) or 1); nx, ny = -(by-ay)*k, (bx-ax)*k
            cuff = self.curve((ax-nx, ay-ny), (bx, by), (ax+nx, ay+ny), 50)
            self.stroke(big, cuff, '#9a6b10', 8); self.stroke(big, cuff, '#f3c64a', 4)
            d = self.D.Draw(big)
            for i in (5, 11):                          # hoa thêu vàng
                x, y = (pts[i][0]-x0)*S, (pts[i][1]-y0)*S
                for k in range(5):
                    u, w = x + 6*math.cos(k*1.2566), y + 6*math.sin(k*1.2566)
                    d.ellipse((u-4, w-4, u+4, w+4), fill='#f3c64a')
                d.ellipse((x-3, y-3, x+3, y+3), fill='#9a6b10')
            t.alpha_composite(big.resize(t.size, self.I.LANCZOS))
            del self.ox, self.oy, self.S
            self.W, self.H = size
        toes = self.I.new('RGBA', t.size)
        pale = _mix(ALL_COATS[color][1], '#f4ead8', .65)       # nền đặc để bàn chân không bị mờ
        self.D.Draw(t).ellipse((px-x0-rx, py-y0-ry*.8, px-x0+rx, py-y0+ry), fill=pale, outline=ALL_COATS[color][2])
        stamp(t, px, py, self.tuft(color, int(rx*1.8), 2, 90))
        for k, q in enumerate((-.66, -.22, .22, .66)):
            tx, ty = px + q*rx, py + ry*(.75 - q*q*.35)
            self.D.Draw(toes).ellipse((tx-x0-rx*.27, ty-y0-ry*.4, tx-x0+rx*.27, ty-y0+ry*.55), fill=(40, 22, 12, 120))
            self.D.Draw(toes).ellipse((tx-x0-rx*.23, ty-y0-ry*.3, tx-x0+rx*.23, ty-y0+ry*.45), fill=pale, outline=ALL_COATS[color][2])
        t.alpha_composite(toes)
        im.alpha_composite(t, (max(0, x0), max(0, y0)), (max(0, -x0), max(0, -y0)))

    def frame(self, color, held, mx, my, click, grabbed=False, shown=0, tet=False, zod=3):
        self.tet = tet
        color = color % len(CAT_COLORS) if zod == 3 else len(CAT_COLORS) + zod
        if ('body', color, tet) not in self.cache:
            for old in [k for k in self.cache if k[0] == 'body']: del self.cache[old]
        if ('body', color, tet) not in self.cache: self.cache['body', color, tet] = self.body(color, tet) if zod == 3 else self.animal(zod, tet)
        im = self.cache['body', color, tet].copy()
        for side in (-1, 1):
            if held or grabbed:                       # nhắm mắt cười
                d = self.D.Draw(im); x = 200 + side*40
                d.line(self.curve((x-19, 154), (x, 136), (x+19, 154), 16), fill='#fffaf0' if color == 1 else '#1c1410', width=5, joint='curve')
            else: im.alpha_composite(*self.eye(color, side, round((mx-.5)*4)/2, round((my-.5)*4)/2))
        pressed = {CAT_ALIAS.get(v, v) for v in held}
        for vk, (_, _, _, label) in CAT_KEYS.items():
            x, y, w = self.keyspot(vk)
            k = self.key(label, w, vk in pressed)
            if ('small', id(k)) not in self.cache: self.cache['small', id(k)] = k.resize((k.width//self.S, k.height//self.S), self.I.LANCZOS)
            im.alpha_composite(self.cache['small', id(k)], (round(x), round(y)))
        # chuột và tay phải của mèo (bên trái màn hình)
        px, py = 92 - mx*42, 322 - my*14 + (3 if click else 0)
        d = self.D.Draw(im)
        d.ellipse((px-19, py-12, px+19, py+42), fill=(0, 0, 0, 90))
        d.ellipse((px-18, py-18, px+18, py+36), fill='#f3ead3', outline='#2e2318', width=2)
        d.line((px, py+10, px, py+35), fill='#2e2318', width=2)
        d.rounded_rectangle((px-3, py+17, px+3, py+28), 3, fill='#e8622c', outline='#2e2318')
        self.arm(im, color, (148, 240), (px-6, 262), (px, py), 30, (19, 14))
        # tay trái gõ đúng phím
        spot = next((self.keyspot(CAT_ALIAS.get(v, v)) for v in reversed(held) if CAT_ALIAS.get(v, v) in CAT_KEYS), None)
        lx, ly = (spot[0] + spot[2]/2, spot[1] - 3) if spot else (252, 276)
        self.arm(im, color, (252, 240), (max(286, lx+22), (240+ly)/2 - 6), (lx, ly), 26, (14, 11) if spot else (19, 14))
        d = self.D.Draw(im)
        name = key_name(shown)
        if grabbed:
            d.ellipse((193, 192, 207, 208), fill='#8a2f1c', outline='#1c1410', width=2)
            d.polygon([(186, 44), (214, 44), (200, 68)], fill='#fffaf0', outline='#3c3832')
            d.rounded_rectangle((56, 6, 344, 48), 16, fill='#fffaf0', outline='#3c3832', width=3)
            d.text((200, 27), 'Ối Dồi Ôi ! Thả em xuống !', font=self.font(17), fill='#3c3832', anchor='mm')
        elif name:
            d.polygon([(82, 56), (100, 42), (122, 80)], fill='#fffaf0', outline='#3c3832')
            d.ellipse((34, 10, 102, 78), fill='#fffaf0', outline='#3c3832', width=3)
            d.text((68, 44), name, font=self.font(32 if len(name) < 3 else 17), fill='#3c3832', anchor='mm')
        return im


# ---------- TỰ CẬP NHẬT QUA GITHUB RELEASES ----------
VERSION = '1.0'          # mỗi lần phát hành bản mới thì tăng số này
REPO = 'SharkVu/dakey'                # điền 'tên-tài-khoản/tên-repo', để trống là tắt cập nhật
ASSET = 'DaKey.exe'      # tên file đính kèm trong Release

def ver(text): return tuple(int(n) for n in re.findall(r'\d+', text))

def latest_release():
    """Trả về (phiên bản, link, dung lượng, mã sha256) nếu có bản mới hơn."""
    import urllib.request
    req = urllib.request.Request(f'https://api.github.com/repos/{REPO}/releases/latest', headers={'User-Agent': 'DaKey'})
    with urllib.request.urlopen(req, timeout=15) as r: data = json.load(r)
    if ver(data['tag_name']) <= ver(VERSION): return None
    for a in data['assets']:
        if a['name'] == ASSET: return data['tag_name'], a['browser_download_url'], a['size'], a.get('digest') or ''

def download(url, size, digest, path):
    import urllib.request, hashlib
    h, got = hashlib.sha256(), 0
    with urllib.request.urlopen(url, timeout=60) as r, open(path, 'wb') as f:
        while block := r.read(1 << 16):
            f.write(block); h.update(block); got += len(block)
    if got != size or (digest.startswith('sha256:') and digest[7:] != h.hexdigest()):
        os.remove(path); raise ValueError('file tải về bị lỗi')

def updater(u, events):
    """Chạy nền: chưa có mạng thì 10 phút sau thử lại."""
    exe = sys.executable
    try: os.remove(exe + '.old')               # dọn bản cũ của lần cập nhật trước
    except OSError: pass
    time.sleep(10)
    while True:
        try: info = latest_release()
        except Exception: time.sleep(600); continue
        if info:
            tag, url, size, digest = info
            ask = f'Đã có Đa Key {tag} (bạn đang dùng {VERSION}). Cập nhật ngay?'
            if u.MessageBoxW(None, ask, 'Đa Key', 0x4 | 0x20 | 0x10000 | 0x40000) != 6: return   # để lần mở sau
            try:
                download(url, size, digest, exe + '.new')
                events.put(('restart', exe + '.new'))
            except Exception as e:
                u.MessageBoxW(None, f'Không cập nhật được: {e}', 'Đa Key', 0x30 | 0x40000)
            return
        time.sleep(6 * 3600)


def run():
    import ctypes as C, ctypes.wintypes as W, winreg, tkinter as tk
    from tkinter import ttk
    u = C.WinDLL('user32', use_last_error=True); kr = C.WinDLL('kernel32')
    kr.CreateMutexW.restype = W.HANDLE
    mutex = kr.CreateMutexW(None, False, "DaKeyMutex")
    new_exe = [None]
    if kr.GetLastError() == 183:
        u.MessageBoxW(None, "Đa Key đang chạy. Xem biểu tượng ở khay hệ thống (mũi tên ^).", "Đa Key", 0x40)
        return
    st = dict(on=True, mode=0, hot=0, raw='', out='', lit=False, chord=False, keys='', edited=False, page=0)
    load_cfg(); st.update(mode=OPT['mode'], hot=OPT['hot'])
    events = queue.Queue(); MARK = 0xDA4E

    class KB(C.Structure): _fields_ = [('vk',W.DWORD),('scan',W.DWORD),('flags',W.DWORD),('time',W.DWORD),('extra',C.c_size_t)]
    class KI(C.Structure): _fields_ = [('wVk',W.WORD),('wScan',W.WORD),('flags',W.DWORD),('time',W.DWORD),('extra',C.c_size_t)]
    class UN(C.Union): _fields_ = [('ki',KI),('pad',C.c_byte*32)]
    class INPUT(C.Structure): _fields_ = [('type',W.DWORD),('u',UN)]
    PROC = C.WINFUNCTYPE(W.LPARAM, C.c_int, W.WPARAM, W.LPARAM)
    u.CallNextHookEx.argtypes = [W.HHOOK, C.c_int, W.WPARAM, W.LPARAM]; u.CallNextHookEx.restype = W.LPARAM
    u.SetWindowsHookExW.argtypes = [C.c_int, PROC, W.HINSTANCE, W.DWORD]; u.SetWindowsHookExW.restype = W.HHOOK
    kr.GetModuleHandleW.restype = W.HMODULE

    def toggle():
        st['on'] = not st['on']; reset(); events.put(('ui', 0)); events.put(('ting', st['on']))
    def tray_event(name):
        if name == 'toggle': toggle()
        else: events.put((name, 0))
    tray = Tray(tray_event)

    def send(back, text):
        seq = [(8, 0, 0), (8, 0, 2)] * back
        data = text.encode('utf-16-le')
        for i in range(0, len(data), 2):
            code = int.from_bytes(data[i:i+2], 'little'); seq += [(0, code, 4), (0, code, 6)]
        if not seq: return
        arr = (INPUT * len(seq))(*[INPUT(1, UN(ki=KI(vk, sc, fl, 0, MARK))) for vk, sc, fl in seq])
        u.SendInput(len(seq), arr, C.sizeof(INPUT))

    def show(new):
        old = st['out']; n = 0
        while n < min(len(old), len(new)) and old[n] == new[n]: n += 1
        send(len(old) - n, new[n:]); st['out'] = new

    def reset(): st.update(raw='', out='', lit=False, keys='', edited=False, page=0); events.put(('cand', []))

    def bar():                      # cập nhật bảng chọn từ
        m, r = st['mode'], st['raw']
        if not r: items = []
        elif m == 1:
            page = candidates(r)[st['page']*9:][:9]
            items = [f'{i+1}.{w}' for i, (w, _) in enumerate(page)]
        else: items = [st['out']]   # Nhật, Hàn, Pinyin có dấu: hiện chữ đang ghép
        events.put(('cand', items))
    down = lambda vk: u.GetAsyncKeyState(vk) & 0x8000

    def handle(vk):
        """True = nuốt phím."""
        m = st['mode']
        if down(0x11) and down(0x12) and 0x31 <= vk <= 0x36:
            st.update(mode=vk-0x31, on=True); reset(); events.put(('ui', 0)); return True
        if st['hot'] == 1 and vk == 0x5A and down(0x12):
            toggle(); return True
        if down(0x11) or down(0x12) or down(0x5B) or down(0x5C): reset(); return False
        shift = bool(down(0x10))
        sep = ' ' if vk == 0x20 else {0xBC: ',', 0xBE: '.'}.get(vk) if not shift else None
        if sep and (m == 0 or not st['on']):
            word = st['out'] if st['on'] else st['keys']
            new = None
            if OPT['macro'] and (st['on'] or OPT['macro_off']): new = MACROS.get(st['keys']) or MACROS.get(word)
            if new is None and st['on'] and OPT['restore'] and not st['edited'] and word != st['keys'] and invalid(word):
                new = st['keys']
            if new is not None:
                st['out'] = word; show(new + sep); reset(); return True
            reset(); return False
        if vk == 8: st['keys'] = st['keys'][:-1]; st['edited'] = True
        elif 0x41 <= vk <= 0x5A:
            st['keys'] += chr(vk) if shift != bool(u.GetKeyState(0x14) & 1) else chr(vk + 32)
        elif not st['on'] and vk not in (0x10, 0xA0, 0xA1, 0x14): reset()
        if not st['on']: return False
        if m == 1 and st['raw']:
            cands = candidates(st['raw'])
            if vk in (0xBB, 0xBD, 0x21, 0x22) and cands and not shift:     # = - PageUp PageDown: lật trang
                step = 1 if vk in (0xBB, 0x22) else -1
                st['page'] = (st['page'] + step) % ((len(cands) + 8) // 9); bar(); return True
            pick = 0 if vk == 0x20 else vk - 0x31 if 0x31 <= vk <= 0x39 and not shift else -1
            if pick >= 0: pick += st['page'] * 9
            if 0 <= pick < len(cands):
                word, used = cands[pick]; rest = st['raw'][used:]
                show(word + rest)
                if rest: st.update(raw=rest, out=rest, keys=rest, page=0); bar()
                else: reset()
                return True
        if vk == 8 and st['out']:
            if m == 0:
                st['out'] = st['out'][:-1]; st['lit'] = False; return False
            st['raw'] = st['raw'][:-1]; st['page'] = 0
        elif 0x41 <= vk <= 0x5A:
            upper = shift if m == 4 else shift != bool(u.GetKeyState(0x14) & 1)
            ch = chr(vk) if upper else chr(vk + 32)
            if m == 0:
                if st['lit']: new = st['out'] + ch
                else: new, st['lit'] = telex(st['out'], ch, st['keys'])
                show(new); return True
            st['raw'] += ch; st['page'] = 0
        elif m == 5 and st['raw'] and 0x31 <= vk <= 0x35 and not shift: st['raw'] += chr(vk)
        elif vk == 0xBD and m in (2, 3) and not shift: st['raw'] += '-'
        elif vk == 0xDE and m in (2, 3) and st['raw'].endswith('n'): st['raw'] += "'"
        else:
            if vk not in (0x10, 0xA0, 0xA1, 0x14): reset()
            return False
        r = st['raw']
        show(r if m == 1 else pinyin(r) if m == 5 else hangul(r) if m == 4 else kana(r, m == 3))
        bar()
        return True

    @PROC
    def kb_proc(code, wp, lp):
        if code == 0:
            k = C.cast(lp, C.POINTER(KB)).contents
            if k.extra != MARK:
                if OPT['cat']: events.put(('key', (k.vk, wp in (0x100, 0x104))))
                mod = k.vk in (0xA0, 0xA1, 0xA2, 0xA3)
                if wp in (0x100, 0x104):
                    if mod:
                        other = down(0x11) if k.vk in (0xA0, 0xA1) else down(0x10)
                        st['chord'] = bool(other)
                    else:
                        st['chord'] = False
                        try:
                            if handle(k.vk): return 1
                        except Exception: reset()
                elif mod and st['chord'] and st['hot'] == 0:
                    st['chord'] = False; toggle()
        return u.CallNextHookEx(None, code, wp, lp)

    @PROC
    def mouse_proc(code, wp, lp):
        if code == 0 and wp in (0x201, 0x204, 0x207): reset()
        return u.CallNextHookEx(None, code, wp, lp)

    def hook_thread():
        h = kr.GetModuleHandleW(None)
        if not u.SetWindowsHookExW(13, kb_proc, h, 0): events.put(('err', 0))
        u.SetWindowsHookExW(14, mouse_proc, h, 0)
        try: tray.start()
        except Exception: events.put(('err', 0))
        msg = W.MSG()
        while u.GetMessageW(C.byref(msg), None, 0, 0) > 0:
            u.TranslateMessage(C.byref(msg)); u.DispatchMessageW(C.byref(msg))

    # ---------- GIAO DIỆN ----------
    try: C.WinDLL('shcore').SetProcessDpiAwareness(1)        # chữ sắc nét
    except Exception: pass
    root = tk.Tk(); root.title(f"Đa Key {VERSION}"); root.resizable(False, False)
    icons = [tk.PhotoImage(data=ICON64), tk.PhotoImage(data=ICON16)]
    root.iconphoto(True, *icons)
    # ----- PHONG CÁCH CỔ ĐIỂN (cùng màu với logo) -----
    BG, KEY, INK, EDGE, ORANGE, HI = '#cfc2a3', '#f3ead3', '#3c3832', '#8f836a', '#e8622c', '#fffaf0'
    FONT = ('Courier New', 9, 'bold')
    root.configure(bg=BG); root.option_add('*Font', FONT)
    for opt, val in (('*Toplevel.background', BG), ('*Text.background', HI), ('*Text.foreground', INK),
                     ('*Text.insertBackground', INK)):
        root.option_add(opt, val)
    style = ttk.Style(); style.theme_use('clam')
    style.configure('.', font=FONT, background=BG, foreground=INK, bordercolor=EDGE,
                    lightcolor=HI, darkcolor=EDGE, focuscolor=ORANGE)
    style.configure('TButton', background=KEY, borderwidth=3, relief='raised', padding=(7, 3))
    style.map('TButton', background=[('pressed', BG), ('active', HI)], relief=[('pressed', 'sunken')])
    for name in ('TCheckbutton', 'TRadiobutton'):
        style.configure(name, indicatorbackground=HI, indicatorforeground=ORANGE)
        style.map(name, background=[('active', BG)])
    style.configure('TNotebook.Tab', background=EDGE, foreground=HI, padding=(10, 3))
    style.map('TNotebook.Tab', background=[('selected', KEY)], foreground=[('selected', INK)])
    style.configure('TLabelframe', borderwidth=2)
    var = {k: (tk.IntVar if k in ('hot', 'mode', 'catcolor', 'catsize', 'zod') else tk.BooleanVar)(value=OPT[k]) for k in DEFAULTS}
    on = tk.BooleanVar(value=True)
    def apply(*_):
        for k in var: OPT[k] = var[k].get()
        st.update(hot=OPT['hot'], mode=OPT['mode']); reset(); save_cfg()
    def group(book, title):
        f = ttk.Frame(book, padding=10); book.add(f, text=title); return f
    def check(parent, key, text, r, col=0):
        ttk.Checkbutton(parent, text=text, variable=var[key], command=apply).grid(row=r, column=col, sticky='w', padx=(0, 10), pady=2)

    top = ttk.Frame(root, padding=(16, 14, 16, 10)); top.grid(row=0, column=0, sticky='ew')
    top.columnconfigure(1, weight=1)
    ttk.Label(top, image=icons[0]).grid(row=0, column=0, sticky='w', padx=(0, 12))
    title = ttk.Frame(top); title.grid(row=0, column=1, sticky='w')
    ttk.Label(title, text="Đa Key", font=('Courier New', 18, 'bold')).pack(anchor='w')
    ttk.Label(title, text="Bộ gõ Việt, Trung, Nhật, Hàn", foreground='#6f6450').pack(anchor='w')
    dots = []
    for color in (EDGE, ORANGE):
        dot = tk.PhotoImage(width=12, height=12)
        for y in range(12):
            for x in range(12):
                if (x - 5.5)**2 + (y - 5.5)**2 <= 30: dot.put(color, (x, y))
        dots.append(dot)
    status = ttk.Button(top, command=toggle, compound='left', width=12)
    status.grid(row=0, column=2, sticky='e')
    def paint_status(*_):
        status.config(text=tx("  Đang bật" if on.get() else "  Đang tắt"), image=dots[on.get()])
    on.trace_add('write', paint_status); paint_status()
    ttk.Separator(top).grid(row=1, column=0, columnspan=3, sticky='ew', pady=12)
    grid = ttk.Frame(top); grid.grid(row=2, column=0, columnspan=3, sticky='ew', pady=(0, 10))
    tiles = []
    for i, (big, name) in enumerate((('Â', 'Tiếng Việt'), ('中', 'Chữ Hán'), ('あ', 'Hiragana'),
                                     ('ア', 'Katakana'), ('한', 'Tiếng Hàn'), ('pīn', 'Pinyin'))):
        b = tk.Button(grid, text=f"{big}\n{name}", width=12, height=2, relief='raised', bd=4, cursor='hand2', highlightthickness=0,
                      command=lambda i=i: (var['mode'].set(i), apply(), refresh()))
        b.grid(row=i // 3, column=i % 3, padx=2, pady=2, sticky='ew')
        grid.columnconfigure(i % 3, weight=1); tiles.append(b)
    def paint_tiles(*_):
        for i, b in enumerate(tiles):
            sel = i == var['mode'].get()
            color, fg = (ORANGE, HI) if sel else (KEY, INK)
            b.config(bg=color, fg=fg, activebackground=color, activeforeground=fg,
                     relief='sunken' if sel else 'raised', font=('Courier New', 10, 'bold'))
    var['mode'].trace_add('write', paint_tiles); paint_tiles()
    form = ttk.Frame(top); form.grid(row=3, column=0, columnspan=3, sticky='ew')
    for r, text in ((1, "Bảng mã"), (2, "Phím chuyển")):
        ttk.Label(form, text=text).grid(row=r, column=0, sticky='w', padx=(0, 24), pady=4)
    ttk.Label(form, text="Unicode").grid(row=1, column=1, sticky='w')
    keys = ttk.Frame(form); keys.grid(row=2, column=1, sticky='w')
    for i, text in enumerate(("Ctrl + Shift", "Alt + Z")):
        ttk.Radiobutton(keys, text=text, value=i, variable=var['hot'], command=apply).pack(side='left', padx=(0, 16))

    pics = {n: tk.PhotoImage(data=data) for n, (color, data) in BTN_ICONS.items()}
    def paint(b, name): b.config(image=pics[name])
    def button(parent, name, text, cmd):
        b = ttk.Button(parent, text=' ' + text, command=cmd, compound='left')
        paint(b, name); return b

    def place(w):
        """Đặt cửa sổ phụ vào giữa cửa sổ chính."""
        w.withdraw(); w.transient(root); translate(w); w.update_idletasks()
        x = root.winfo_rootx() + (root.winfo_width() - w.winfo_reqwidth()) // 2
        y = root.winfo_rooty() + (root.winfo_height() - w.winfo_reqheight()) // 2
        w.geometry(f'+{x}+{y}'); w.deiconify(); w.focus_force()
    def show_help():
        w = tk.Toplevel(root); w.title("Hướng dẫn"); w.resizable(False, False)
        book = ttk.Notebook(w); book.pack(padx=10, pady=10)
        for name, body in HELP[LANG[0]]:
            page = ttk.Frame(book, padding=14); book.add(page, text=name)
            ttk.Label(page, text=body, justify='left').pack(anchor='nw')
        book.select((1, 2, 3, 3, 4, 2)[st['mode']])
        button(w, 'close', "Đóng", w.destroy).pack(pady=(0, 10))
        place(w)
    def about():
        w = tk.Toplevel(root); w.title(f"About Đa Key {VERSION}"); w.resizable(False, False)
        top = ttk.LabelFrame(w, padding=10); top.pack(fill='x', padx=12, pady=(10, 6))
        ttk.Label(top, image=icons[0]).grid(row=0, column=0, rowspan=3, sticky='n', padx=(0, 12))
        ttk.Label(top, text="Đa Key - Chương trình bàn phím đa ngôn ngữ").grid(row=0, column=1, sticky='w')
        site = ttk.Frame(top); site.grid(row=1, column=1, sticky='w', pady=8)
        ttk.Label(site, text="Web site:").pack(side='left', padx=(0, 16))
        link = tk.Label(site, text="toolgame-zeta.vercel.app", bg=BG, fg='#a8401a', cursor='hand2', font=('Courier New', 9, 'underline'))
        link.pack(side='left'); link.bind('<Button-1>', lambda e: webbrowser.open("https://toolgame-zeta.vercel.app"))
        ttk.Label(top, text="Bản quyền (C) 2026 Shark Vũ (Vũ Trung Kiên)").grid(row=2, column=1, sticky='w')
        txt = tk.Text(w, width=56, height=9, font=FONT, wrap='word', padx=8, pady=6, relief='solid', bd=1)
        txt.pack(padx=12)
        txt.insert('1.0', tx("Đa Key là chương trình bàn phím cho Windows, hỗ trợ gõ tiếng Việt, tiếng Trung, tiếng Nhật và tiếng Hàn.\n\n"
                            "Tác giả:\n        Shark Vũ (Vũ Trung Kiên)\n\nWebsite:\n        toolgame-zeta.vercel.app"))
        txt.config(state='disabled')
        button(w, 'close', "Đóng", w.destroy).pack(pady=10)
        place(w)

    extra = ttk.Notebook(root)
    f = group(extra, "Gõ phím")
    check(f, 'free', "Cho phép gõ tự do", 0); check(f, 'restore', "Khôi phục từ gõ sai", 1)
    check(f, 'new', "Đặt dấu kiểu oà, uý", 2); check(f, 'sound', "Chuông khi bật/tắt", 3)
    f = group(extra, "Gõ tắt")
    check(f, 'macro', "Cho phép gõ tắt", 0); check(f, 'macro_off', "Gõ tắt cả khi tắt tiếng Việt", 1)
    def edit_macros():
        w = tk.Toplevel(root); w.title("Bảng gõ tắt")
        ttk.Label(w, text="Mỗi dòng: từ tắt=nội dung (ví dụ vn=Việt Nam)").pack(padx=8, pady=6)
        txt = tk.Text(w, width=44, height=12); txt.pack(padx=8)
        txt.insert('1.0', '\n'.join(f"{k}={v}" for k, v in MACROS.items()))
        def done(): save_macros(txt.get('1.0', 'end')); w.destroy()
        ttk.Button(w, text="Lưu", command=done).pack(pady=8)
        place(w)
    button(f, 'list', "Bảng gõ tắt...", edit_macros).grid(row=2, column=0, sticky='w', pady=4)
    f = group(extra, "Mèo Méo")
    check(f, 'cat', "Bật Mèo Méo", 0)
    check(f, 'catkey', "Hiện phím vừa gõ (tắt đi khi nhập mật khẩu)", 3)
    colors = ttk.Frame(f); colors.grid(row=1, column=0, sticky='w', pady=(6, 0))
    for i, (name, _, _) in enumerate(CAT_COLORS):
        ttk.Radiobutton(colors, text=name, value=i, variable=var['catcolor'], command=apply).grid(row=i//4, column=i%4, sticky='w', padx=(0, 8))
    ttk.Label(f, text="Kéo để di chuyển, chuột phải để tắt Mèo Méo.").grid(row=2, column=0, sticky='w', pady=(6, 0))
    sizes = ttk.Frame(f); sizes.grid(row=4, column=0, sticky='w', pady=(6, 0))
    ttk.Label(sizes, text="Kích thước").pack(side='left', padx=(0, 8))
    for n in (50, 75, 100, 125, 150):
        ttk.Radiobutton(sizes, text=f"{n}%", value=n, variable=var['catsize'], command=apply).pack(side='left', padx=(0, 6))
    check(f, 'tet', "Mặc đồ Tết", 5)
    zf = ttk.Frame(f); zf.grid(row=6, column=0, sticky='w', pady=(6, 0))
    ttk.Label(zf, text="Con giáp (màu ở trên chỉ dành cho Mão)").grid(row=0, column=0, columnspan=6, sticky='w')
    for i, z in enumerate(ZODIAC):
        ttk.Radiobutton(zf, text=z[0], value=i, variable=var['zod'], command=apply).grid(row=1 + i//6, column=i % 6, sticky='w', padx=(0, 8))
    f = group(extra, "Hệ thống")
    check(f, 'dialog', "Bật hội thoại này khi khởi động", 0)
    RUN = r"Software\Microsoft\Windows\CurrentVersion\Run"
    auto = tk.BooleanVar()
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN) as k: winreg.QueryValueEx(k, "DaKey"); auto.set(True)
    except OSError: pass
    def set_auto():
        cmd = f'"{sys.executable}"' if getattr(sys, 'frozen', False) else f'"{sys.executable.replace("python.exe","pythonw.exe")}" "{os.path.abspath(__file__)}"'
        cmd += ' --startup'                 # mở cùng máy thì ẩn xuống khay
        OPT['startup'] = auto.get(); save_cfg()
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN, 0, winreg.KEY_SET_VALUE) as k:
            if auto.get(): winreg.SetValueEx(k, "DaKey", 0, winreg.REG_SZ, cmd)
            else:
                try: winreg.DeleteValue(k, "DaKey")
                except OSError: pass
    auto.set(OPT.get('startup', True))     # mặc định bật
    try: set_auto()                        # ghi lại đường dẫn mỗi lần mở
    except OSError: pass
    ttk.Checkbutton(f, text="Khởi động cùng Windows", variable=auto, command=set_auto).grid(row=1, column=0, sticky='w', pady=2)

    def hide():
        if tray.ok: root.withdraw()
        else: root.iconify()
    def expand(flip=True):
        if flip: var['expanded'].set(not var['expanded'].get()); apply()
        if var['expanded'].get(): extra.grid(row=1, column=0, sticky='ew', padx=16)
        else: extra.grid_remove()
        wide = var['expanded'].get()
        more['text'] = tx(' Thu nhỏ' if wide else ' Mở rộng')
        paint(more, 'up' if wide else 'down')
    def info(title, text):
        w = tk.Toplevel(root); w.title(title); w.resizable(False, False)
        ttk.Label(w, text=text, justify='left', padding=(20, 16)).pack()
        button(w, 'close', "Đóng", w.destroy).pack(pady=(0, 12))
        place(w)
    def defaults():
        for k, v in DEFAULTS.items():
            if k != 'expanded': var[k].set(v)
        apply(); refresh()
    button(f, 'reset', "Khôi phục mặc định", defaults).grid(row=2, column=0, sticky='w', pady=(8, 0))
    foot = ttk.Frame(root, padding=(16, 12)); foot.grid(row=2, column=0, sticky='ew')
    more = button(foot, 'down', "Mở rộng", expand); more.pack(side='left')
    button(foot, 'help', "Hướng dẫn", show_help).pack(side='left', padx=6)
    button(foot, 'info', "Thông tin", about).pack(side='left')
    button(foot, 'quit', "Kết thúc", root.destroy).pack(side='right')
    button(foot, 'close', "Đóng", hide).pack(side='right', padx=6)
    root.protocol('WM_DELETE_WINDOW', hide)
    def translate(w):
        if isinstance(w, ttk.Notebook):
            for tab in w.tabs(): w.tab(tab, text=tx(w.tab(tab, 'text')))
        elif 'text' in w.keys() and str(w.cget('text')):
            w.config(text=tx(str(w.cget('text'))))
        if isinstance(w, tk.Toplevel): w.title(tx(w.title()))
        for child in w.winfo_children(): translate(child)
    def switch_language(*_):
        LANG[0] = (0, 1, 2, 2, 3, 1)[var['mode'].get()]
        translate(root)
    var['mode'].trace_add('write', switch_language); switch_language()
    root.update_idletasks()                                   # mở ở giữa màn hình
    root.geometry(f'+{(root.winfo_screenwidth() - root.winfo_reqwidth()) // 2}'
                  f'+{max(0, (root.winfo_screenheight() - root.winfo_reqheight()) // 2 - 20)}')
    expand(False)

    pop = tk.Toplevel(root); pop.overrideredirect(True); pop.attributes('-topmost', True); pop.geometry('+-3000+-3000')
    lab = tk.Label(pop, bg='#f3ead3', fg='#3c3832', font=('Microsoft YaHei', 13), padx=10, pady=5, bd=1, relief='solid'); lab.pack()
    pop.update_idletasks()
    hwnd = u.GetParent(pop.winfo_id()) or pop.winfo_id()
    u.SetWindowLongW(hwnd, -20, u.GetWindowLongW(hwnd, -20) | 0x08000080)     # không cướp focus

    def on_top():                   # đẩy bảng lên trên cùng, không cướp focus
        u.SetWindowPos(hwnd, W.HWND(-1), 0, 0, 0, 0, 0x0001 | 0x0002 | 0x0010 | 0x0040)

    def place_pop():
        pop.update_idletasks()
        w, h = pop.winfo_reqwidth(), pop.winfo_reqheight()
        px, py = root.winfo_pointerx(), root.winfo_pointery()
        left, top = u.GetSystemMetrics(76), u.GetSystemMetrics(77)     # tính cả nhiều màn hình
        right, bottom = left + u.GetSystemMetrics(78), top + u.GetSystemMetrics(79)
        x = max(left, min(px + 12, right - w))
        y = py + 20 if py + 20 + h <= bottom else py - h - 12
        pop.geometry(f'+{x}+{y}'); on_top()

    # ----- cửa sổ mèo -----
    u.SetWindowPos.argtypes = [W.HWND, W.HWND, C.c_int, C.c_int, C.c_int, C.c_int, W.UINT]
    KEYCOLOR = '#ff00fe'                      # màu này trở thành trong suốt
    pet = tk.Toplevel(root); pet.withdraw(); pet.overrideredirect(True)
    pet.attributes('-topmost', True); pet.attributes('-transparentcolor', KEYCOLOR)
    canvas = tk.Canvas(pet, width=400, height=382, bg=KEYCOLOR, highlightthickness=0); canvas.pack()
    def dims():                               # cỡ cửa sổ theo % đã chọn
        k = var['catsize'].get() / 100
        return round(400 * k), round(382 * k)
    def resize(*_):                           # đổi cỡ, giữ nguyên góc dưới bên phải
        w, h = dims()
        pet.update_idletasks()
        right, bottom = pet.winfo_x() + int(canvas['width']), pet.winfo_y() + int(canvas['height'])
        canvas.config(width=w, height=h); last[0] = None
        pet.geometry(f'{w}x{h}+{right - w}+{bottom - h}')
    def corner():                             # góc dưới bên phải, ngay trên taskbar
        area = W.RECT()
        if u.SystemParametersInfoW(0x30, 0, C.byref(area), 0): right, bottom = area.right, area.bottom
        else: right, bottom = root.winfo_screenwidth(), root.winfo_screenheight() - 48
        w, h = dims()
        pet.geometry(f'{w}x{h}+{right - w}+{bottom - h}')
    pet.update_idletasks()
    pet_hwnd = u.GetParent(pet.winfo_id()) or pet.winfo_id()
    u.SetWindowLongW(pet_hwnd, -20, u.GetWindowLongW(pet_hwnd, -20) | 0x08000080)
    try: art = CatArt()                       # có Pillow thì dùng bản vẽ mịn
    except ImportError: art = None
    shot = [None]
    def render(state):
        k = var['catsize'].get() / 100
        if not art:
            draw_cat(canvas, *state[:7]); canvas.scale('all', 0, 0, k, k); return
        from PIL import Image, ImageTk
        im = art.frame(*state)
        if k != 1: im = im.resize(dims(), Image.LANCZOS)
        out = Image.new('RGB', im.size, KEYCOLOR)   # cắt mép gọn để không viền tím
        out.paste(im.convert('RGB'), (0, 0), im.getchannel('A').point(lambda v: 255 if v > 140 else 0))
        shot[0] = ImageTk.PhotoImage(out, master=pet)
        canvas.delete('all'); canvas.create_image(0, 0, image=shot[0], anchor='nw')
    grab, held, last, raised, typed = [0, 0], {}, [None], [0], [0, 0]
    grabbed = [False]
    def pick(e):
        grab[:] = e.x, e.y; grabbed[0] = True
        wav = os.path.join(app_dir(), 'meo.wav')   # có file này thì mèo phát tiếng
        if os.path.exists(wav):
            import winsound
            winsound.PlaySound(wav, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT)
    def drop(e): grabbed[0] = False
    def drag(e): pet.geometry(f'+{e.x_root - grab[0]}+{e.y_root - grab[1]}')
    def close(e): var['cat'].set(False); apply()
    canvas.bind('<Button-1>', pick); canvas.bind('<B1-Motion>', drag)
    canvas.bind('<Button-3>', close)
    canvas.bind('<ButtonRelease-1>', drop)
    def show_pet(*_):
        held.clear(); typed[:] = 0, 0; last[0] = None; grabbed[0] = False
        if var['cat'].get(): corner(); pet.deiconify(); pet.attributes('-topmost', True)
        else: pet.withdraw()
    canvas.config(width=dims()[0], height=dims()[1])
    var['catsize'].trace_add('write', resize)
    var['cat'].trace_add('write', show_pet); show_pet()
    def animate():
        if var['cat'].get():
            now = time.monotonic()
            if now - raised[0] > .5:          # luôn nổi trên cùng, không cướp focus
                raised[0] = now
                u.SetWindowPos(W.HWND(pet_hwnd), W.HWND(-1), 0, 0, 0, 0, 0x0001 | 0x0002 | 0x0010)
            for vk, (is_down, t) in list(held.items()):   # giữ tay ít nhất 0,1 giây
                if (not is_down and now - t > .1) or now - t > 1.5: del held[vk]
            mx = min(1, max(0, root.winfo_pointerx() / max(1, root.winfo_screenwidth())))
            my = min(1, max(0, root.winfo_pointery() / max(1, root.winfo_screenheight())))
            state = (var['catcolor'].get(), tuple(sorted(held, key=lambda k: held[k][1])), round(mx * 25) / 25, round(my * 25) / 25, bool(down(1) or down(2)), grabbed[0],
                     typed[0] if var['catkey'].get() and now - typed[1] < .9 else 0,
                     var['tet'].get(), var['zod'].get())
            if state != last[0]: last[0] = state; render(state)
        root.after(66 if var['cat'].get() else 300, animate)   # khoảng 15 hình mỗi giây
    animate()

    shown = [False]
    def refresh():
        on.set(st['on'])
        if OPT['mode'] != st['mode']: OPT['mode'] = st['mode']; var['mode'].set(st['mode']); save_cfg()
        root.title(f"Đa Key {VERSION}  [{('VI','中','あ','ア','한','PY')[st['mode']] if st['on'] else 'EN'}]")
        icon = ('V','中','あ','ア','한','P')[st['mode']] if st['on'] else 'E'
        tray.update(icon, 0xC8202F if st['on'] else 0x1F5FBF)
    def poll():
        while not events.empty():
            kind, data = events.get()
            if kind == 'key':
                vk, is_down = data
                if is_down:
                    held[vk] = (True, time.monotonic())
                    if var['cat'].get(): typed[:] = vk, time.monotonic()
                elif vk in held: held[vk] = (False, held[vk][1])
            elif kind == 'ui': refresh()
            elif kind == 'ting':
                if var['sound'].get(): ting(data)
            elif kind == 'open': root.deiconify(); root.lift(); root.focus_force()
            elif kind == 'restart': new_exe[0] = data; root.destroy(); return
            elif kind == 'quit': root.destroy(); return
            elif kind == 'err': root.title("Đa Key: không bắt được bàn phím")
            elif data:
                lab['text'] = '  '.join(data); shown[0] = True; place_pop()
            else: shown[0] = False; pop.geometry('+-3000+-3000')
        if shown[0]: on_top()       # cửa sổ khác giành lên thì đẩy lại
        root.after(30, poll)
    refresh(); poll()
    threading.Thread(target=hook_thread, daemon=True).start()
    if not OPT['dialog'] or '--startup' in sys.argv: root.after(600, hide)
    if REPO and getattr(sys, 'frozen', False):
        threading.Thread(target=updater, args=(u, events), daemon=True).start()
    root.mainloop()
    tray.remove()
    if new_exe[0]:                              # thay file exe rồi mở lại
        import subprocess
        exe = sys.executable
        try:
            os.replace(exe, exe + '.old')
            try: os.replace(new_exe[0], exe)
            except OSError: os.replace(exe + '.old', exe); raise
        except OSError:
            u.MessageBoxW(None, 'Không ghi đè được file cũ. Hãy để DaKey.exe ở thư mục được phép ghi.', 'Đa Key', 0x30)
        kr.CloseHandle(W.HANDLE(mutex))         # để bản mới mở được
        subprocess.Popen([exe], env=dict(os.environ, PYINSTALLER_RESET_ENVIRONMENT='1'))

if __name__ == '__main__':
    run()