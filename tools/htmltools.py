SPACE = ' '
TAG_OPTION_STRICT = False

def par(name, val):
    if val==None:
        return ''
    return f" {name}=\"{val}\""

def enclose(tagname, id=None, cl=None):
    return f"<{tagname}{par('id', id)}{par('class', cl)}>{chr(123)}{chr(125)}</{tagname}>"

def h1(text):
    return enclose('h1').format(text)

def h2(text):
    return enclose('h2').format(text)

def h3(text):
    return enclose('h3').format(text)

def h4(text):
    return enclose('h4').format(text)

def h5(text):
    return enclose('h5').format(text)

def h6(text):
    return enclose('h6').format(text)

def div(content, id=None, cl=None):
    return enclose('div', id, cl).format(content)

def p(content, id=None, cl=None):
    return enclose('p', id, cl).format(content)

def ul(iterablelist):
    html_ul = "<ul>{}</ul>"
    html_items = ''
    for item in iterablelist:
        html_items += f"<li>{item}</li>"
    return html_ul.format(html_items)

def span(content, id=None, cl=None):
    return enclose('span', id, cl).format(content)

def bold(text):
    return enclose('b').format(text)

def italic(text):
    return enclose('i').format(text)

def underline(text):
    return enclose('u').format(text)

def upper(text):
    return text.upper()

def lower(text):
    return text.lower()

def br(strict=True):
    if strict or TAG_OPTION_STRICT:
        return "<br/>"
    return "<br>"

def hr(strict=False):
    if strict or TAG_OPTION_STRICT:
        return "<hr/>"
    return "<hr>"

if __name__ == '__main__':
    #TAG_OPTION_STRICT=True
    htmltext = div(h1("Ein Überschrift")+hr(), cl='abc', id=123)
    print(htmltext)
    htmltext = htmltext+br()+italic(bold('Metin'))+SPACE+underline(bold(upper('Acikalin')))
    print(htmltext)
