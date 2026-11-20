from pathlib import Path

from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.pagesizes import A5
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas


OUT = Path("output/pdf/PROTOTIPO_CONTEUDO_CARDAPIO_MARGO_A5_v04.pdf")
W, H = A5
CREAM = HexColor("#F9EBE0")
GRAY = HexColor("#E5E1DC")
MID = HexColor("#77716D")
DARK = HexColor("#2E2926")
ACCENT = HexColor("#A3AD82")
PINK = HexColor("#FFADC9")


def text(c, x, y, value, size=8, font="Helvetica", color=DARK):
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawString(x, y, value)


def centered(c, x, y, value, size=8, font="Helvetica-Bold", color=DARK):
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawCentredString(x, y, value)


def wrap(c, x, y, value, width, size=7, leading=9, font="Helvetica", color=DARK, max_lines=8):
    words = value.split()
    lines, line = [], ""
    for word in words:
        trial = (line + " " + word).strip()
        if stringWidth(trial, font, size) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    for i, ln in enumerate(lines[:max_lines]):
        text(c, x, y - i * leading, ln, size, font, color)
    return y - min(len(lines), max_lines) * leading


def box(c, x, y, w, h, label=None, fill=None, dashed=False, radius=5):
    c.saveState()
    if dashed:
        c.setDash(3, 3)
    c.setStrokeColor(MID)
    c.setLineWidth(.65)
    if fill:
        c.setFillColor(fill)
        c.roundRect(x, y, w, h, radius, stroke=1, fill=1)
    else:
        c.roundRect(x, y, w, h, radius, stroke=1, fill=0)
    c.restoreState()
    if label:
        centered(c, x + w / 2, y + h / 2 - 3, label, 7, color=MID)


def header(c, face, title, subtitle=""):
    left = 54 if face % 2 else 34
    right = 34 if face % 2 else 54
    c.setFillColor(CREAM)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(HexColor("#B8B0A9"))
    c.setDash(2, 2)
    c.line(left - 12 if face % 2 else W - right + 12, 0,
           left - 12 if face % 2 else W - right + 12, H)
    c.setDash()
    text(c, left, H - 32, title.upper(), 13, "Helvetica-Bold")
    if subtitle:
        text(c, left, H - 46, subtitle, 6.6, color=MID)
    text(c, left, 16, f"FACE {face}  |  WIREFRAME - NAO E ARTE FINAL", 5.5, color=MID)
    return left, right


def price_row(c, x, y, name, price="R$ --", desc="", width=120, marker=False):
    text(c, x, y, name, 7.1, "Helvetica-Bold")
    c.setFont("Helvetica-Bold", 6.7)
    c.setFillColor(DARK)
    c.drawRightString(x + width, y, price)
    if marker:
        c.setFillColor(PINK)
        c.circle(x - 6, y + 2, 3, stroke=0, fill=1)
    if desc:
        text(c, x, y - 9, desc, 5.5, color=MID)
    c.setStrokeColor(HexColor("#CEC7C1"))
    c.line(x, y - 13, x + width, y - 13)


def ratio(c, x, y, dark=.5):
    c.setFillColor(white)
    c.circle(x, y, 10, stroke=1, fill=1)
    c.setFillColor(DARK)
    c.wedge(x - 10, y - 10, x + 10, y + 10, 90, 360 * dark, stroke=0, fill=1)


def page1(c):
    left, right = header(c, 1, "Capa", "Pouca informacao; impacto visual e reconhecimento")
    box(c, left, 150, W-left-right, H-230, fill=GRAY)
    centered(c, W/2+10, H-155, "LOGO MARGO", 18)
    centered(c, W/2+10, H-180, "CARDAPIO", 10, color=MID)
    box(c, left+30, 220, W-left-right-60, 150, "ILUSTRACAO / PERSONAGEM", dashed=True)
    centered(c, W/2+10, 125, "Elemento grafico discreto", 7, color=MID)


def page2(c):
    left, right = header(c, 2, "Boas-vindas", "Uma abertura editorial, curta e com personalidade")
    text(c, left, H-105, "PODE CHEGAR.", 18, "Helvetica-Bold")
    text(c, left, H-128, "O TEMPO AQUI PASSA", 18, "Helvetica-Bold")
    text(c, left, H-151, "DIFERENTE.", 18, "Helvetica-Bold")
    box(c, W-right-118, H-245, 118, 116, "PERSONAGEM / GESTO", dashed=True)
    wrap(c, left, H-190,
         "Cafe especial, cozinha autoral e uma casa feita para comer bem, encontrar pessoas e ficar mais um pouco.",
         W-left-right-138, 7.2, 10)
    y = 238
    labels = [("BEBER", "cafes e descobertas"), ("COMER", "cozinha da Bruna"), ("FICAR", "tempo e encontros")]
    colw = (W-left-right-16)/3
    for i, (a, b) in enumerate(labels):
        x = left + i*(colw+8)
        box(c, x, y, colw, 86, fill=white)
        c.setFillColor([ACCENT, PINK, GRAY][i]); c.circle(x+colw/2, y+57, 13, stroke=0, fill=1)
        centered(c, x+colw/2, y+31, a, 7.5)
        centered(c, x+colw/2, y+17, b, 5.3, "Helvetica", MID)
    box(c, left, 92, W-left-right, 105, "GRAFISMO / FRASE CURTA / DETALHE DA CASA", dashed=True)


def page3(c):
    left, right = header(c, 3, "Por onde eu comeco?", "Um mapa rapido para chegar na sua xicara")
    text(c, left, H-88, "ESCOLHA PELO QUE VOCE", 12, "Helvetica-Bold")
    text(c, left, H-105, "QUER SENTIR.", 12, "Helvetica-Bold")
    text(c, left, H-125, "Nao precisa decorar nomes. So seguir a vontade do momento.", 6.4, color=MID)

    # Centro visual: xicara / ponto de partida.
    cx, cy = W/2+6, H-315
    c.setFillColor(DARK); c.circle(cx, cy, 48, stroke=0, fill=1)
    c.setStrokeColor(white); c.setLineWidth(2)
    c.arc(cx-20, cy-12, cx+20, cy+16, 180, 180)
    c.arc(cx+15, cy-2, cx+39, cy+18, 270, 180)
    centered(c, cx, cy-30, "COMECE AQUI", 6.2, color=white)

    paths = [
        (left, H-225, 132, 88, ACCENT, "PURO E INTENSO", "Ristretto, espresso, V60"),
        (W-right-132, H-225, 132, 88, GRAY, "LEVE E LONGO", "Carioca, cold brew, filtrados"),
        (left, 178, 132, 88, PINK, "CREMOSO", "Cortado, latte, cappuccino"),
        (W-right-132, 178, 132, 88, HexColor("#E8C68A"), "DOCE E AUTORAL", "Mocha, bombom, caramelo"),
    ]
    for x, y, w, h, fill, title, examples in paths:
        box(c, x, y, w, h, fill=fill, radius=14)
        text(c, x+11, y+h-24, title, 7.2, "Helvetica-Bold")
        wrap(c, x+11, y+h-40, examples, w-22, 5.8, 7, max_lines=3)
    c.setStrokeColor(MID); c.setLineWidth(.8)
    c.line(left+132, H-181, cx-48, cy+18)
    c.line(W-right-132, H-181, cx+48, cy+18)
    c.line(left+132, 222, cx-48, cy-18)
    c.line(W-right-132, 222, cx+48, cy-18)

    text(c, left, 141, "QUENTE OU GELADO?", 7.2, "Helvetica-Bold")
    text(c, left, 126, "A mesma vontade pode apontar para caminhos diferentes.", 5.8, color=MID)
    c.setFillColor(ACCENT); c.roundRect(W-right-108, 117, 50, 24, 12, stroke=0, fill=1)
    c.setFillColor(PINK); c.roundRect(W-right-53, 117, 50, 24, 12, stroke=0, fill=1)
    centered(c, W-right-83, 125, "QUENTE", 5.8)
    centered(c, W-right-28, 125, "GELADO", 5.8)
    c.setStrokeColor(MID); c.line(left, 100, W-right, 100)
    text(c, left, 80, "AINDA NA DUVIDA?", 7.5, "Helvetica-Bold")
    text(c, left, 65, "Conta pra gente o que voce gosta. A equipe ajuda a escolher.", 6.1)


def page4(c):
    left, right = header(c, 4, "Metodos de preparo", "Desenho do equipamento + resultado na xicara + preco")
    methods = [
        ("V60", "Japao", "Limpo, leve e aromatico.", "R$ 18 / 30"),
        ("KALITA", "Japao", "Equilibrado, limpo e aromatico.", "R$ 18 / 30"),
        ("KOAR", "confirmar", "Descricao e volume a confirmar.", "R$ 18 / 30"),
        ("CLEVER", "Taiwan", "Doce, limpo e encorpado.", "R$ 18"),
        ("AEROPRESS", "Estados Unidos", "Macio, limpo e cheio de sabor.", "R$ 18"),
        ("PRENSA FRANCESA", "Franca", "Corpo denso e aroma intenso.", "R$ 30"),
    ]
    colw = (W-left-right-12)/2
    y0 = H-180
    for i, (name, origin, desc, price) in enumerate(methods):
        x = left + (i%2)*(colw+12)
        y = y0 - (i//2)*142
        box(c, x, y, colw, 116, fill=white)
        box(c, x+10, y+35, 48, 67, "DESENHO", dashed=True)
        text(c, x+68, y+92, name, 8, "Helvetica-Bold")
        text(c, x+68, y+78, origin, 5.8, color=MID)
        wrap(c, x+68, y+62, desc, colw-78, 5.8, 7)
        text(c, x+10, y+13, price, 5.7, "Helvetica-Bold", MID)


def page5(c):
    left, right = header(c, 5, "Cafes quentes", "Duas colunas; proporcao pequena; simples/duplo agrupados")
    items = [
        ("Ristretto", "R$ 8", "20 ml | curto, concentrado e intenso"),
        ("Espresso", "R$ 9 / 11", "30 / 60 ml | encorpado e com crema"),
        ("Carioca", "R$ 12 / 13", "200 ml | espresso com agua; leve e longo"),
        ("Piccolo", "R$ 13", "40 ml | ristretto com um toque de crema"),
        ("Macchiato", "R$ 15 / 16", "50 / 80 ml | espresso marcado com crema"),
        ("Cortado", "R$ 16", "120 ml | espresso e leite em partes iguais"),
        ("Cafe Bombom", "R$ 18", "120 ml | espresso e leite condensado"),
        ("Latte", "R$ 16", "240 ml | espresso e bastante leite"),
        ("Cappuccino Italiano", "R$ 18", "240 ml | espresso, leite e crema"),
        ("Flat White", "R$ 16", "240 ml | espresso, leite e pouca crema"),
        ("Mocha", "R$ 18", "240 ml | espresso, chocolate e leite"),
        ("Latte Caramelo Salgado", "R$ 20", "240 ml | caramelo salgado e leite"),
        ("Latte Mel & Aveia", "R$ 22", "240 ml | mel e bebida de aveia"),
        ("Red Eye", "R$ 18", "~205 ml | coado com duas doses de espresso"),
        ("Irlandes Brasileiro", "R$ 22", "~170 ml | cachaca e acucar mascavo"),
    ]
    colw = (W-left-right-14)/2
    for i, (name, price, desc) in enumerate(items):
        col, row = i%2, i//2
        x = left + col*(colw+14)
        y = H-92-row*58
        ratio(c, x+11, y-4, .25 + (i%4)*.15)
        price_row(c, x+28, y, name, price, desc, colw-28, marker=name in {"Irlandes Brasileiro"})
    text(c, left, 62, "SIMBOLOS:  leite  |  ovo  |  gluten  |  alcool", 6.2, "Helvetica-Bold")
    text(c, left, 48, "Alternativas sem lactose e vegetal aparecem como possibilidade de troca.", 5.7, color=MID)


def page6(c):
    left, right = header(c, 6, "Gelados e outras bebidas", "Graficos de proporcao em todas as opcoes")
    groups = [
        ("CAFES GELADOS", [
            ("Cold Brew", "R$ 10", "300 ml | suave e pouco amargo"),
            ("Latino Americano", "R$ 13", "300 ml | leve, longo e refrescante"),
            ("Espresso Tonica", "R$ 15", "300 ml | tonica e limao-siciliano"),
            ("Latte Caramelo Gelado", "R$ 20", "300 ml | caramelo salgado e leite"),
            ("Mocha Gelado", "R$ 18", "300 ml | chocolate e leite"),
            ("Caipirinha de Espresso", "R$ 22", "300 ml | limao e cachaca ouro"),
            ("Carajillo", "R$ 22", "300 ml | espresso e Licor 43"),
        ]),
        ("OUTRAS QUENTES", [
            ("Matcha Quente", "R$ 15", "240 ml | cremoso, sem cafe"),
            ("Chai Latte", "R$ 15", "240 ml | cha, especiarias e leite"),
            ("Chocolate Quente", "R$ 15", "volume e receita a confirmar"),
            ("Fluffy", "R$ 8", "140 ml | espuma e granulados"),
        ]),
        ("OUTRAS GELADAS", [
            ("Matcha Gelado", "R$ 18", "300 ml | refrescante, sem cafe"),
            ("Soda Italiana", "R$ 12", "300 ml | xarope e agua com gas"),
            ("Cha Gelado", "R$ 12", "300 ml | forte e aromatico"),
            ("Mate Margo", "R$ 18", "300 ml | limao e gengibre"),
            ("Xeque Mate", "R$ 22", "300 ml | Mate Margo e cachaca"),
        ]),
    ]
    colw = (W-left-right-14)/2
    columns = [(groups[0],), (groups[1], groups[2])]
    for col, column_groups in enumerate(columns):
        x = left + col*(colw+14)
        y = H-88
        for title, items in column_groups:
            text(c, x, y, title, 7.5, "Helvetica-Bold")
            c.setStrokeColor(ACCENT); c.line(x, y-5, x+colw, y-5)
            y -= 27
            for i, (name, price, desc) in enumerate(items):
                ratio(c, x+10, y-3, .25 + ((i+col)%4)*.15)
                text(c, x+27, y+2, name, 6.2, "Helvetica-Bold")
                c.setFont("Helvetica-Bold", 5.8); c.setFillColor(DARK); c.drawRightString(x+colw, y+2, price)
                if name in {"Caipirinha de Espresso", "Carajillo", "Xeque Mate"}:
                    c.setFillColor(PINK); c.circle(x+22, y+4, 2.5, stroke=0, fill=1)
                text(c, x+27, y-8, desc, 4.7, color=MID)
                y -= 48
            y -= 12
    text(c, left, 38, "Rodape: proporcoes + legenda de leite, ovo, gluten, alcool e adaptacoes.", 5.6, color=MID)


def page7(c):
    left, right = header(c, 7, "Da cozinha para a mesa", "Menu em duas colunas; sem caixas de interface")
    text(c, left, H-92, "COMIDA PARA DIVIDIR,", 11, "Helvetica-Bold")
    text(c, left, H-108, "PROVAR E FICAR.", 11, "Helvetica-Bold")
    box(c, W-right-116, H-170, 116, 82, "ILUSTRACAO LINEAR\nMAO + FOCACCIA", dashed=True)
    c.setStrokeColor(DARK); c.setLineWidth(1.1); c.line(left, H-185, W-right, H-185)

    col_gap = 20
    colw = (W-left-right-col_gap)/2
    x1, x2 = left, left+colw+col_gap
    text(c, x1, H-208, "PARA COMPARTILHAR", 7.5, "Helvetica-Bold", ACCENT)
    text(c, x2, H-208, "DA COZINHA", 7.5, "Helvetica-Bold", PINK)

    def menu_item(x, y, name, desc, price, pending=False):
        text(c, x, y, name, 6.9, "Helvetica-Bold", MID if pending else DARK)
        c.setFont("Helvetica-Bold", 6.2); c.setFillColor(MID if pending else DARK)
        c.drawRightString(x+colw, y, price)
        wrap(c, x, y-12, desc, colw, 5.2, 6.3, color=MID, max_lines=3)
        c.setStrokeColor(HexColor("#C9C0B8")); c.setLineWidth(.5)
        c.line(x, y-42, x+colw, y-42)
        return y-57

    y1 = H-238
    y1 = menu_item(x1, y1, "Focaccia + trio de molhos", "Alecrim ou bacon; geleia, chimichurri e manteiga.", "R$ 25")
    y1 = menu_item(x1, y1, "Focaccia vegana + trio", "Alecrim, geleia de tomate e chimichurri.", "R$ 25")
    box(c, x1, 175, colw, 118, "ILUSTRACAO / INGREDIENTES", dashed=True)
    text(c, x1, 151, "Confira tambem as opcoes", 6.5, "Helvetica-Bold")
    text(c, x1, 138, "disponiveis na vitrine.", 6.5, "Helvetica-Bold")

    y2 = H-238
    y2 = menu_item(x2, y2, "Croque Meu Senhor", "Linguica Joinville, bechamel, mucarela e parmesao.", "R$ 38")
    y2 = menu_item(x2, y2, "Toast Gruyere", "Descricao a confirmar. Vegetariano.", "R$ 32")
    y2 = menu_item(x2, y2, "Toast de tomate confit", "Descricao a confirmar. Vegetariano.", "R$ 32")
    y2 = menu_item(x2, y2, "Novo item", "Nome, descricao e preco em definicao.", "--", pending=True)
    y2 = menu_item(x2, y2, "Novo item", "Nome, descricao e preco em definicao.", "--", pending=True)

    c.setStrokeColor(DARK); c.line(left, 104, W-right, 104)
    text(c, left, 88, "SIMBOLOS NO NOME: leite | ovo | gluten | vegetariano | vegano", 5.6, color=MID)
    text(c, left, 73, "A disponibilidade da vitrine varia ao longo do dia.", 5.6, color=MID)


def page8(c):
    left, right = header(c, 8, "Contracapa variavel", "Face pensada para mudar sem alterar o miolo")
    box(c, left, 150, W-left-right, H-245, fill=ACCENT)
    centered(c, W/2-10, H-145, "AREA DE TROCA", 14)
    centered(c, W/2-10, H-165, "sazonal / evento / frase / personagem", 7, color=MID)
    box(c, left+35, 225, W-left-right-70, 180, "ILUSTRACAO OU DESTAQUE", dashed=True)
    centered(c, W/2-10, 115, "@margocafesespeciais", 7, color=MID)


OUT.parent.mkdir(parents=True, exist_ok=True)
c = canvas.Canvas(str(OUT), pagesize=A5)
c.setTitle("Wireframe do cardapio Margô - A5")
for fn in [page1, page2, page3, page4, page5, page6, page7, page8]:
    fn(c)
    c.showPage()
c.save()
print(OUT.resolve())
