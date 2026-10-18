const pptxgen = require('pptxgenjs');
const { iconPng } = require('./icons.js');

// ---- Palette ---------------------------------------------------------
const NAVY = '0D1321';   // dominant dark background
const BLUE = '1D2D50';   // secondary / headers on light bg
const RED = 'E63946';    // accent
const GREEN = '06D6A0';  // terminal / success accent
const WHITE = 'FFFFFF';
const CARD = 'F5F6FA';   // light card background
const MUTED = '5C6B8A';  // muted text on light bg
const MUTED_DARK = 'AEB9D6'; // muted text on dark bg
const BORDER = 'E1E5F0';

const FONT_HEAD = 'Cambria';
const FONT_BODY = 'Calibri';
const FONT_MONO = 'Courier New';

async function main() {
  const icons = {};
  const iconSpecs = [
    ['FaTerminal', WHITE], ['FaTerminal', RED],
    ['FaShieldAlt', WHITE], ['FaBug', WHITE], ['FaBalanceScale', WHITE],
    ['FaFlagCheckered', WHITE], ['FaBookOpen', WHITE],
    ['FaExclamationTriangle', WHITE], ['FaExclamationTriangle', RED],
    ['FaDatabase', WHITE], ['FaLayerGroup', WHITE], ['FaFileExport', WHITE],
    ['FaUserSecret', WHITE], ['FaPaperPlane', WHITE], ['FaSearch', WHITE],
    ['FaCheckCircle', WHITE], ['FaCheckCircle', GREEN], ['FaListOl', WHITE],
    ['FaWifi', WHITE], ['FaLaptopCode', WHITE], ['FaUsers', WHITE],
    ['FaLightbulb', WHITE], ['FaLock', WHITE], ['FaUnlockAlt', WHITE],
    ['FaTimesCircle', WHITE], ['FaTimesCircle', RED],
  ];
  for (const [name, color] of iconSpecs) {
    icons[name + '_' + color] = await iconPng(name, color, 256);
  }
  const icon = (name, color = WHITE) => icons[name + '_' + color];

  const pres = new pptxgen();
  pres.defineLayout({ name: 'WIDE', width: 13.333, height: 7.5 });
  pres.layout = 'WIDE';

  const W = 13.333, H = 7.5;

  // ---- helpers ---------------------------------------------------------

  function badge(slide, { x, y, d = 0.7, fill = RED, iconName, iconColor = WHITE, iconScale = 0.55 }) {
    slide.addShape(pres.ShapeType.ellipse, { x, y, w: d, h: d, fill: { color: fill }, line: { type: 'none' } });
    const isz = d * iconScale;
    slide.addImage({ data: icon(iconName, iconColor), x: x + (d - isz) / 2, y: y + (d - isz) / 2, w: isz, h: isz });
  }

  function card(slide, { x, y, w, h, fill = CARD, line = BORDER }) {
    slide.addShape(pres.ShapeType.roundRect, {
      x, y, w, h, rectRadius: 0.08,
      fill: { color: fill }, line: { color: line, width: 1 },
    });
  }

  function terminalCard(slide, { x, y, w, h, lines }) {
    slide.addShape(pres.ShapeType.roundRect, {
      x, y, w, h, rectRadius: 0.1,
      fill: { color: NAVY }, line: { color: '2A3A66', width: 1 },
    });
    slide.addText(lines, {
      x: x + 0.35, y: y + 0.3, w: w - 0.7, h: h - 0.6,
      isTextBox: true, fontFace: FONT_MONO, fontSize: 13, color: WHITE,
      align: 'left', valign: 'top', lineSpacing: 19,
    });
  }

  function slideTitle(slide, text, { color = BLUE, dark = false } = {}) {
    slide.addText(text, {
      x: 0.6, y: 0.45, w: W - 1.2, h: 0.8, isTextBox: true,
      fontFace: FONT_HEAD, fontSize: 32, bold: true,
      color: dark ? WHITE : color, align: 'left', valign: 'top', margin: 0,
    });
  }

  function footer(slide, n, dark = false) {
    slide.addText('SQLMAP · Segurança de Sistemas', {
      x: 0.6, y: H - 0.45, w: 6, h: 0.3, isTextBox: true,
      fontFace: FONT_BODY, fontSize: 9, color: dark ? MUTED_DARK : MUTED, margin: 0,
    });
    slide.addText(String(n), {
      x: W - 1.1, y: H - 0.45, w: 0.5, h: 0.3, isTextBox: true,
      fontFace: FONT_BODY, fontSize: 9, color: dark ? MUTED_DARK : MUTED, align: 'right', margin: 0,
    });
  }

  function bgFill(slide, color) {
    slide.background = { color };
  }

  // =======================================================================
  // Slide 1 — Capa
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, NAVY);
    badge(s, { x: 10.3, y: 0.9, d: 2.0, fill: RED, iconName: 'FaTerminal', iconColor: WHITE, iconScale: 0.5 });
    s.addText('SQLMAP', {
      x: 0.7, y: 2.9, w: 9.3, h: 1.3, isTextBox: true,
      fontFace: FONT_HEAD, fontSize: 60, bold: true, color: WHITE, margin: 0,
    });
    s.addText('Automação de Testes de Injeção SQL', {
      x: 0.7, y: 4.15, w: 9.3, h: 0.6, isTextBox: true,
      fontFace: FONT_BODY, fontSize: 22, italic: true, color: 'B7C4E0', margin: 0,
    });
    s.addText('Segurança de Sistemas  ·  ADS  ·  Setembro / 2026', {
      x: 0.7, y: 6.55, w: 9, h: 0.4, isTextBox: true,
      fontFace: FONT_BODY, fontSize: 14, color: MUTED_DARK, margin: 0,
    });
  }

  // =======================================================================
  // Slide 2 — Agenda
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, WHITE);
    slideTitle(s, 'Agenda');
    const items = [
      ['FaShieldAlt', 'Introdução', 'Pentest e o papel do SQL Injection'],
      ['FaBug', 'Conceito', 'O que é SQL Injection'],
      ['FaTerminal', 'SQLMAP na prática', 'Funcionamento e exemplos'],
      ['FaBalanceScale', 'Comparativo', 'SQLMAP x outras ferramentas'],
      ['FaFlagCheckered', 'Exercício prático', 'Explorando a Loja Insegura'],
      ['FaBookOpen', 'Conclusão', 'Defesas e referências'],
    ];
    const colW = 5.85, rowH = 1.55, gx = 0.6, gy = 1.65, gap = 0.45;
    items.forEach((it, i) => {
      const col = i % 2, row = Math.floor(i / 2);
      const x = gx + col * (colW + gap);
      const y = gy + row * (rowH + 0.15);
      badge(s, { x, y: y + 0.05, d: 0.7, fill: BLUE, iconName: it[0] });
      s.addText(it[1], {
        x: x + 0.9, y: y - 0.02, w: colW - 0.95, h: 0.45, isTextBox: true,
        fontFace: FONT_HEAD, fontSize: 17, bold: true, color: BLUE, margin: 0, valign: 'bottom',
      });
      s.addText(it[2], {
        x: x + 0.9, y: y + 0.42, w: colW - 0.95, h: 0.6, isTextBox: true,
        fontFace: FONT_BODY, fontSize: 12.5, color: MUTED, margin: 0, valign: 'top',
      });
    });
    footer(s, 2);
  }

  // =======================================================================
  // Slide 3 — Contexto: Pentest & OWASP
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, WHITE);
    slideTitle(s, 'Onde o SQL Injection entra no pentest');

    s.addText(
      [
        { text: 'Testes de invasão simulam ataques reais para encontrar falhas antes que um atacante o faça.', options: { breakLine: true } },
        { text: 'SQL Injection é uma das vulnerabilidades mais críticas do OWASP Top 10 — categoria A03:2021 (Injection).', options: { breakLine: true } },
        { text: 'Permite ler, alterar ou apagar dados, além de burlar autenticação.', options: { breakLine: true } },
        { text: 'Ferramentas de automação, como o SQLMAP, tornam a fase de exploração mais rápida e sistemática.', options: {} },
      ],
      {
        x: 0.6, y: 1.5, w: 6.1, h: 3.9, isTextBox: true,
        fontFace: FONT_BODY, fontSize: 15, color: BLUE, valign: 'top', margin: 0, paraSpaceAfter: 12,
      }
    );

    card(s, { x: 6.95, y: 1.5, w: 5.8, h: 3.9 });
    badge(s, { x: 7.35, y: 1.85, d: 0.65, fill: RED, iconName: 'FaExclamationTriangle' });
    s.addText('A03:2021', {
      x: 8.2, y: 1.8, w: 4.3, h: 0.7, isTextBox: true,
      fontFace: FONT_HEAD, fontSize: 34, bold: true, color: BLUE, margin: 0,
    });
    s.addText('OWASP Top 10 — Injection', {
      x: 8.2, y: 2.45, w: 4.3, h: 0.4, isTextBox: true,
      fontFace: FONT_BODY, fontSize: 13, color: MUTED, margin: 0,
    });
    s.addText('Categoria que reúne SQL, NoSQL, OS command e LDAP Injection — falhas causadas pela falta de separação entre código e dados fornecidos pelo usuário.', {
      x: 7.35, y: 3.15, w: 5.0, h: 2.0, isTextBox: true,
      fontFace: FONT_BODY, fontSize: 13, color: BLUE, valign: 'top', margin: 0,
    });

    // process flow
    const steps = ['Reconhecimento\ne varredura', 'Exploração\n(SQLMAP atua aqui)', 'Pós-\nexploração', 'Relatório'];
    const bw = 2.8, bh = 1.05, bx0 = 0.6, by = 5.75, gap = 0.34;
    steps.forEach((label, i) => {
      const x = bx0 + i * (bw + gap);
      const isHighlight = i === 1;
      s.addShape(pres.ShapeType.roundRect, {
        x, y: by, w: bw, h: bh, rectRadius: 0.08,
        fill: { color: isHighlight ? RED : CARD },
        line: { color: isHighlight ? RED : BORDER, width: 1 },
      });
      s.addText(label, {
        x: x + 0.1, y: by, w: bw - 0.2, h: bh, isTextBox: true,
        fontFace: FONT_BODY, fontSize: 13, bold: isHighlight, color: isHighlight ? WHITE : BLUE,
        align: 'center', valign: 'middle', margin: 0,
      });
      if (i < steps.length - 1) {
        s.addShape(pres.ShapeType.rightArrow, {
          x: x + bw + 0.03, y: by + bh / 2 - 0.1, w: 0.28, h: 0.2,
          fill: { color: MUTED }, line: { type: 'none' },
        });
      }
    });
    footer(s, 3);
  }

  // =======================================================================
  // Slide 4 — Conceito: O que é SQL Injection
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, WHITE);
    slideTitle(s, 'SQL Injection: o conceito');

    s.addText(
      [
        { text: 'SQL Injection ocorre quando dados de entrada do usuário são inseridos diretamente em um comando SQL, sem validação ou parametrização.', options: { breakLine: true } },
        { text: 'Causa raiz: ', options: { bold: true, breakLine: false } },
        { text: 'concatenação de strings na montagem da consulta, em vez de prepared statements.', options: { breakLine: true } },
        { text: 'Impactos possíveis: ', options: { bold: true, breakLine: false } },
        { text: 'leitura indevida de dados, bypass de autenticação, alteração/exclusão de registros e, em cenários extremos, execução de comandos no servidor.', options: {} },
      ],
      {
        x: 0.6, y: 1.55, w: 5.9, h: 5.3, isTextBox: true,
        fontFace: FONT_BODY, fontSize: 14.5, color: BLUE, valign: 'top', margin: 0, paraSpaceAfter: 14,
      }
    );

    s.addText('❌  Vulnerável', {
      x: 6.85, y: 1.5, w: 5.9, h: 0.35, isTextBox: true,
      fontFace: FONT_BODY, fontSize: 14, bold: true, color: RED, margin: 0,
    });
    terminalCard(s, {
      x: 6.85, y: 1.9, w: 5.9, h: 1.85,
      lines: 'sql = (\n  "SELECT * FROM usuarios "\n  f"WHERE usuario = \'{u}\' "\n  f"AND senha = \'{p}\'"\n)\ncur.execute(sql)',
    });

    s.addText('✅  Seguro (parâmetro / placeholder)', {
      x: 6.85, y: 3.95, w: 5.9, h: 0.35, isTextBox: true,
      fontFace: FONT_BODY, fontSize: 14, bold: true, color: '2C5F2D', margin: 0,
    });
    terminalCard(s, {
      x: 6.85, y: 4.35, w: 5.9, h: 2.35,
      lines: 'sql = (\n  "SELECT * FROM usuarios "\n  "WHERE usuario = ? AND senha = ?"\n)\ncur.execute(sql, (u, p))',
    });
    footer(s, 4);
  }

  // =======================================================================
  // Slide 5 — O que é o SQLMAP
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, WHITE);
    slideTitle(s, 'O que é o SQLMAP');

    s.addText(
      'Ferramenta de código aberto, escrita em Python, que automatiza a detecção e a exploração de falhas de SQL Injection. Criada em 2006, é hoje o padrão de facto usado por pentesters e vem pré-instalada no Kali Linux.',
      {
        x: 0.6, y: 1.45, w: W - 1.2, h: 1.1, isTextBox: true,
        fontFace: FONT_BODY, fontSize: 15, color: BLUE, valign: 'top', margin: 0,
      }
    );

    const feats = [
      ['FaDatabase', 'Multi-SGBD', 'MySQL, PostgreSQL, SQL Server, Oracle, SQLite e mais'],
      ['FaLayerGroup', 'Múltiplas técnicas', 'Boolean, error-based, UNION, time-based, stacked, out-of-band'],
      ['FaFileExport', 'Dump automatizado', 'Extrai bancos, tabelas, colunas e dados com um comando'],
      ['FaUserSecret', 'Pós-exploração', 'Shell no SO, leitura/escrita de arquivos, escalonamento'],
    ];
    const colW = 5.85, rowH = 2.05, gx = 0.6, gy = 2.8, gap = 0.45;
    feats.forEach((it, i) => {
      const col = i % 2, row = Math.floor(i / 2);
      const x = gx + col * (colW + gap);
      const y = gy + row * (rowH + 0.3);
      card(s, { x, y, w: colW, h: rowH });
      badge(s, { x: x + 0.3, y: y + 0.3, d: 0.65, fill: BLUE, iconName: it[0] });
      s.addText(it[1], {
        x: x + 1.15, y: y + 0.28, w: colW - 1.4, h: 0.4, isTextBox: true,
        fontFace: FONT_HEAD, fontSize: 16, bold: true, color: BLUE, margin: 0,
      });
      s.addText(it[2], {
        x: x + 1.15, y: y + 0.72, w: colW - 1.4, h: 1.1, isTextBox: true,
        fontFace: FONT_BODY, fontSize: 12.5, color: MUTED, margin: 0, valign: 'top',
      });
    });
    footer(s, 5);
  }

  // =======================================================================
  // Slide 6 — Como funciona (fluxo)
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, WHITE);
    slideTitle(s, 'Como o SQLMAP funciona');

    const steps = [
      ['FaPaperPlane', 'Envia payloads', 'Testa variações do parâmetro alvo (aspas, operadores, atrasos)'],
      ['FaSearch', 'Compara respostas', 'Analisa diferenças de conteúdo, erro ou tempo de resposta'],
      ['FaCheckCircle', 'Confirma a injeção', 'Identifica a técnica válida e o SGBD utilizado'],
      ['FaListOl', 'Enumera e explora', 'Lista bancos, tabelas e dados; oferece opções avançadas'],
    ];
    const bw = 2.75, gap = 0.35, x0 = 0.6, y0 = 2.0;
    steps.forEach((it, i) => {
      const x = x0 + i * (bw + gap);
      badge(s, { x: x + bw / 2 - 0.45, y: y0, d: 0.9, fill: i === steps.length - 1 ? RED : BLUE, iconName: it[0], iconScale: 0.5 });
      s.addText(String(i + 1), {
        x: x + bw / 2 - 0.15, y: y0 - 0.15, w: 0.3, h: 0.3, isTextBox: true,
        fontFace: FONT_HEAD, fontSize: 12, bold: true, color: MUTED, align: 'center', margin: 0,
      });
      s.addText(it[1], {
        x, y: y0 + 1.05, w: bw, h: 0.45, isTextBox: true,
        fontFace: FONT_HEAD, fontSize: 15, bold: true, color: BLUE, align: 'center', margin: 0,
      });
      s.addText(it[2], {
        x, y: y0 + 1.5, w: bw, h: 1.3, isTextBox: true,
        fontFace: FONT_BODY, fontSize: 12, color: MUTED, align: 'center', valign: 'top', margin: 0,
      });
      if (i < steps.length - 1) {
        s.addShape(pres.ShapeType.rightArrow, {
          x: x + bw + 0.03, y: y0 + 0.35, w: 0.28, h: 0.2,
          fill: { color: MUTED }, line: { type: 'none' },
        });
      }
    });

    card(s, { x: 0.6, y: 5.35, w: W - 1.2, h: 1.35, fill: CARD });
    s.addText(
      [
        { text: 'Na prática: ', options: { bold: true, color: BLUE } },
        { text: 'o testador informa apenas a URL (ou requisição HTTP) do alvo — todo o processo de teste e confirmação da injeção é conduzido automaticamente pela ferramenta.', options: { color: BLUE } },
      ],
      { x: 0.95, y: 5.35, w: W - 1.9, h: 1.35, isTextBox: true, fontFace: FONT_BODY, fontSize: 14, valign: 'middle', margin: 0 }
    );
    footer(s, 6);
  }

  // =======================================================================
  // Slide 7 — Técnicas suportadas
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, WHITE);
    slideTitle(s, 'Técnicas de injeção suportadas');

    const techs = [
      ['Boolean-based blind', 'Avalia respostas verdadeiro/falso da aplicação'],
      ['Error-based', 'Extrai dados através de mensagens de erro do banco'],
      ['UNION query-based', 'Anexa um SELECT extra à consulta original'],
      ['Stacked queries', "Executa comandos adicionais separados por ';'"],
      ['Time-based blind', 'Mede atrasos induzidos (ex.: SLEEP()) para inferir dados'],
      ['Out-of-band', 'Exfiltra dados por canais alternativos (DNS/HTTP)'],
    ];
    const colW = 3.95, rowH = 2.0, gx = 0.6, gy = 1.6, gapx = 0.3, gapy = 0.3;
    techs.forEach((it, i) => {
      const col = i % 3, row = Math.floor(i / 3);
      const x = gx + col * (colW + gapx);
      const y = gy + row * (rowH + gapy);
      card(s, { x, y, w: colW, h: rowH });
      s.addText(it[0], {
        x: x + 0.25, y: y + 0.25, w: colW - 0.5, h: 0.65, isTextBox: true,
        fontFace: FONT_HEAD, fontSize: 15.5, bold: true, color: RED, valign: 'top', margin: 0,
      });
      s.addText(it[1], {
        x: x + 0.25, y: y + 0.95, w: colW - 0.5, h: 0.95, isTextBox: true,
        fontFace: FONT_BODY, fontSize: 12.5, color: BLUE, valign: 'top', margin: 0,
      });
    });
    footer(s, 7);
  }

  // =======================================================================
  // Slide 8 — Exemplo prático 1 (detecção)
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, WHITE);
    slideTitle(s, 'Exemplo prático: detecção');
    terminalCard(s, {
      x: 0.6, y: 1.5, w: W - 1.2, h: 5.0,
      lines:
        '$ sqlmap -u "http://192.168.1.50:5000/produto?id=1" --batch\n\n' +
        '[11:44:30] [INFO] testing connection to the target URL\n' +
        "[11:44:31] [INFO] testing if GET parameter 'id' is dynamic\n" +
        "[11:44:31] [INFO] GET parameter 'id' appears to be 'AND boolean-based\n" +
        "  blind - WHERE or HAVING clause' injectable\n" +
        "[11:44:31] [INFO] heuristic test shows back-end DBMS could be 'SQLite'\n\n" +
        'sqlmap identified the following injection point(s):\n' +
        '  Parameter: id (GET)\n' +
        '    Type: UNION query\n' +
        '    Title: Generic UNION query (NULL) - 4 columns\n' +
        '    Payload: id=1 UNION ALL SELECT NULL,NULL,NULL,...-- -\n\n' +
        'back-end DBMS: SQLite',
    });
    s.addText('Saída real, capturada rodando o sqlmap contra o ambiente do exercício.', {
      x: 0.6, y: 6.6, w: W - 1.2, h: 0.3, isTextBox: true,
      fontFace: FONT_BODY, fontSize: 11, italic: true, color: MUTED, margin: 0,
    });
    footer(s, 8);
  }

  // =======================================================================
  // Slide 9 — Exemplo prático 2 (enumeração e dump)
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, WHITE);
    slideTitle(s, 'Exemplo prático: enumeração e dump');
    terminalCard(s, {
      x: 0.6, y: 1.5, w: W - 1.2, h: 5.0,
      lines:
        '$ sqlmap -u "http://192.168.1.50:5000/produto?id=1" \\\n' +
        '    --batch -T usuarios --dump\n\n' +
        'Database: <current>\n' +
        'Table: usuarios\n' +
        '[3 entries]\n' +
        '+----+-------+-------------------+-------------+\n' +
        '| id | admin | senha             | usuario     |\n' +
        '+----+-------+-------------------+-------------+\n' +
        '| 1  | 1     | S3nh4S3cr3ta!2026 | admin       |\n' +
        '| 2  | 0     | joao123           | joao.silva  |\n' +
        '| 3  | 0     | maria456          | maria.souza |\n' +
        '+----+-------+-------------------+-------------+\n\n' +
        "[INFO] table 'usuarios' dumped to CSV file",
    });
    s.addText('Saída real, capturada rodando o sqlmap contra o ambiente (Loja Insegura).', {
      x: 0.6, y: 6.6, w: W - 1.2, h: 0.3, isTextBox: true,
      fontFace: FONT_BODY, fontSize: 11, italic: true, color: MUTED, margin: 0,
    });
    footer(s, 9);
  }

  // =======================================================================
  // Slide 10 — Flags úteis
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, WHITE);
    slideTitle(s, 'Opções úteis de linha de comando');

    const flags = [
      ['--batch', 'Aceita respostas padrão sem interromper para perguntar'],
      ['--level / --risk', 'Controlam profundidade e agressividade dos testes'],
      ['--dbs / --tables / --dump', 'Enumeram bancos, tabelas e extraem dados'],
      ['--forms', 'Detecta e testa formulários HTML automaticamente'],
      ['--tamper', 'Scripts para contornar WAFs e filtros'],
      ['--os-shell', 'Tenta obter um shell no sistema operacional'],
      ['--technique', 'Restringe a técnica de injeção usada'],
      ['--crawl', 'Rastreia links do site em busca de parâmetros'],
    ];
    const colW = 5.85, rowH = 1.1, gx = 0.6, gy = 1.55, gap = 0.45;
    flags.forEach((it, i) => {
      const col = i % 2, row = Math.floor(i / 2);
      const x = gx + col * (colW + gap);
      const y = gy + row * (rowH + 0.18);
      s.addText(it[0], {
        x, y, w: colW, h: 0.4, isTextBox: true,
        fontFace: FONT_MONO, fontSize: 15, bold: true, color: RED, margin: 0,
      });
      s.addText(it[1], {
        x, y: y + 0.4, w: colW, h: 0.6, isTextBox: true,
        fontFace: FONT_BODY, fontSize: 12.5, color: BLUE, valign: 'top', margin: 0,
      });
    });
    footer(s, 10);
  }

  // =======================================================================
  // Slide 11 — Comparativo de ferramentas (tabela)
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, WHITE);
    slideTitle(s, 'SQLMAP x ferramentas similares');

    const headerOpts = { bold: true, color: WHITE, fill: { color: BLUE }, fontFace: FONT_BODY, fontSize: 12, valign: 'middle' };
    const cellOpts = { color: BLUE, fontFace: FONT_BODY, fontSize: 11, valign: 'middle', fill: { color: WHITE } };
    const cellOptsAlt = { ...cellOpts, fill: { color: CARD } };

    const rows = [
      [
        { text: 'Ferramenta', options: headerOpts },
        { text: 'Interface', options: headerOpts },
        { text: 'Curva de aprendizado', options: headerOpts },
        { text: 'Recursos', options: headerOpts },
        { text: 'Comunidade / atualizações', options: headerOpts },
      ],
      [
        { text: 'SQLMAP', options: { ...cellOpts, bold: true } },
        { text: 'CLI', options: cellOpts },
        { text: 'Média (--batch simplifica)', options: cellOpts },
        { text: 'Muito completos: multi-SGBD, todas as técnicas, dump, os-shell, tamper', options: cellOpts },
        { text: 'Muito ativa (GitHub); atualizações frequentes', options: cellOpts },
      ],
      [
        { text: 'Havij', options: { ...cellOptsAlt, bold: true } },
        { text: 'GUI (Windows)', options: cellOptsAlt },
        { text: 'Baixa', options: cellOptsAlt },
        { text: 'Limitados; foco em MySQL/MSSQL', options: cellOptsAlt },
        { text: 'Descontinuada; versões piratas com malware', options: cellOptsAlt },
      ],
      [
        { text: 'jSQL Injection', options: { ...cellOpts, bold: true } },
        { text: 'GUI (Java)', options: cellOpts },
        { text: 'Baixa a média', options: cellOpts },
        { text: 'Bom suporte multi-SGBD; multiplataforma', options: cellOpts },
        { text: 'Ativa, porém comunidade pequena', options: cellOpts },
      ],
      [
        { text: 'Burp Suite', options: { ...cellOptsAlt, bold: true } },
        { text: 'GUI (proxy/suite)', options: cellOptsAlt },
        { text: 'Média a alta', options: cellOptsAlt },
        { text: 'Suíte completa de teste web; SQLi é só uma parte', options: cellOptsAlt },
        { text: 'Muito ativa; versão Pro paga', options: cellOptsAlt },
      ],
      [
        { text: 'Teste manual', options: { ...cellOpts, bold: true } },
        { text: 'Navegador / terminal', options: cellOpts },
        { text: 'Alta', options: cellOpts },
        { text: 'Total controle, porém lento e sujeito a erro humano', options: cellOpts },
        { text: 'Depende do conhecimento do testador', options: cellOpts },
      ],
    ];

    s.addTable(rows, {
      x: 0.6, y: 1.55, w: W - 1.2, h: 5.1,
      colW: [1.7, 1.55, 2.15, 3.85, 2.98],
      border: { type: 'solid', color: BORDER, pt: 1 },
      autoPage: false,
    });
    footer(s, 11);
  }

  // =======================================================================
  // Slide 12 — Análise crítica
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, WHITE);
    slideTitle(s, 'Análise crítica: por que o SQLMAP se destaca');

    const cols = [
      ['Facilidade de uso', 'Curva inicial em CLI, mas --batch e --forms tornam o uso acessível já na primeira execução.'],
      ['Recursos e capacidades', 'O mais completo do grupo: multi-SGBD, todas as técnicas de injeção e pós-exploração.'],
      ['Desempenho', 'Detecção rápida no modo padrão; testes com --level/--risk altos são mais lentos, porém mais completos.'],
      ['Comunidade e suporte', 'Projeto open-source mais popular da categoria, com atualizações frequentes no GitHub.'],
    ];
    const colW = 2.85, gap = 0.28, x0 = 0.6, y0 = 1.6, h = 5.0;
    cols.forEach((it, i) => {
      const x = x0 + i * (colW + gap);
      card(s, { x, y: y0, w: colW, h, fill: i === 0 || i === 2 ? CARD : WHITE, line: BORDER });
      s.addShape(pres.ShapeType.roundRect, {
        x, y: y0, w: colW, h: 0.08, rectRadius: 0, fill: { color: RED }, line: { type: 'none' },
      });
      s.addText(it[0], {
        x: x + 0.25, y: y0 + 0.35, w: colW - 0.5, h: 0.9, isTextBox: true,
        fontFace: FONT_HEAD, fontSize: 15, bold: true, color: BLUE, valign: 'top', margin: 0,
      });
      s.addText(it[1], {
        x: x + 0.25, y: y0 + 1.3, w: colW - 0.5, h: h - 1.55, isTextBox: true,
        fontFace: FONT_BODY, fontSize: 12, color: MUTED, valign: 'top', margin: 0,
      });
    });
    footer(s, 12);
  }

  // =======================================================================
  // Slide 13 — Exercício: Ambiente e cenário
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, NAVY);
    slideTitle(s, 'Exercício prático: Loja Insegura', { dark: true });

    const cy = 3.0, cx = W / 2;
    badge(s, { x: cx - 0.55, y: cy - 0.55, d: 1.1, fill: RED, iconName: 'FaWifi', iconScale: 0.5 });
    s.addText('Rede "SegSistemas-Lab"', {
      x: cx - 1.6, y: cy + 0.65, w: 3.2, h: 0.4, isTextBox: true,
      fontFace: FONT_BODY, fontSize: 13, bold: true, color: WHITE, align: 'center', margin: 0,
    });

    // left node
    const lx = 1.6, ly = 2.0;
    badge(s, { x: lx, y: ly, d: 1.0, fill: BLUE, iconName: 'FaLaptopCode', iconScale: 0.5 });
    s.addText('Notebook do apresentador\n(Loja Insegura em Flask)', {
      x: lx - 0.9, y: ly + 1.1, w: 2.8, h: 0.7, isTextBox: true,
      fontFace: FONT_BODY, fontSize: 12, color: 'CADCFC', align: 'center', valign: 'top', margin: 0,
    });
    s.addShape(pres.ShapeType.line, {
      x: lx + 1.0, y: ly + 0.5, w: cx - 0.55 - (lx + 1.0), h: 0,
      line: { color: '2A3A66', width: 1.5, dashType: 'dash' },
    });

    // right node
    const rx = W - 1.6 - 1.0, ry = 2.0;
    badge(s, { x: rx, y: ry, d: 1.0, fill: BLUE, iconName: 'FaUsers', iconScale: 0.5 });
    s.addText('Notebooks da turma\n(SQLMAP)', {
      x: rx - 0.9, y: ry + 1.1, w: 2.8, h: 0.7, isTextBox: true,
      fontFace: FONT_BODY, fontSize: 12, color: 'CADCFC', align: 'center', valign: 'top', margin: 0,
    });
    s.addShape(pres.ShapeType.line, {
      x: cx + 0.55, y: ry + 0.5, w: rx - (cx + 0.55), h: 0,
      line: { color: '2A3A66', width: 1.5, dashType: 'dash' },
    });

    card(s, { x: 1.6, y: 5.15, w: W - 3.2, h: 1.55, fill: '16203A', line: '2A3A66' });
    s.addText(
      [
        { text: 'Objetivo: ', options: { bold: true, color: WHITE } },
        { text: 'encontrar a falha de SQL Injection e usar o SQLMAP para extrair a flag da tabela ', options: { color: 'CADCFC' } },
        { text: 'segredos', options: { fontFace: FONT_MONO, color: GREEN } },
        { text: '.', options: { color: 'CADCFC' } },
      ],
      { x: 1.95, y: 5.15, w: W - 3.9, h: 1.55, isTextBox: true, fontFace: FONT_BODY, fontSize: 15, valign: 'middle', margin: 0 }
    );
    footer(s, 13, true);
  }

  // =======================================================================
  // Slide 14 — Exercício: Passo a passo
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, WHITE);
    slideTitle(s, 'Passo a passo do exercício (≈30 min)');

    const steps = [
      ['0–5 min', 'Demonstração', 'Apresentador executa um comando básico do SQLMAP ao vivo'],
      ['5–20 min', 'Exploração pela turma', 'Alunos tentam localizar e explorar a falha por conta própria'],
      ['20–25 min', 'Revisão da flag', 'Quem conseguiu mostra o resultado; revisão do comando vencedor'],
      ['25–30 min', 'Fechamento', 'Discussão sobre riscos reais e como se proteger (defesas)'],
    ];
    const bw = 2.85, gap = 0.32, x0 = 0.6, y0 = 2.0;
    steps.forEach((it, i) => {
      const x = x0 + i * (bw + gap);
      card(s, { x, y: y0, w: bw, h: 3.6, fill: i === 1 ? CARD : WHITE, line: BORDER });
      s.addText(it[0], {
        x: x + 0.2, y: y0 + 0.25, w: bw - 0.4, h: 0.4, isTextBox: true,
        fontFace: FONT_MONO, fontSize: 13, bold: true, color: RED, margin: 0,
      });
      s.addText(it[1], {
        x: x + 0.2, y: y0 + 0.7, w: bw - 0.4, h: 0.8, isTextBox: true,
        fontFace: FONT_HEAD, fontSize: 16, bold: true, color: BLUE, valign: 'top', margin: 0,
      });
      s.addText(it[2], {
        x: x + 0.2, y: y0 + 1.5, w: bw - 0.4, h: 1.9, isTextBox: true,
        fontFace: FONT_BODY, fontSize: 12.5, color: MUTED, valign: 'top', margin: 0,
      });
      if (i < steps.length - 1) {
        s.addShape(pres.ShapeType.rightArrow, {
          x: x + bw + 0.02, y: y0 + 1.7, w: 0.26, h: 0.2,
          fill: { color: MUTED }, line: { type: 'none' },
        });
      }
    });
    footer(s, 14);
  }

  // =======================================================================
  // Slide 15 — Exercício: Dicas progressivas
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, WHITE);
    slideTitle(s, 'Dicas progressivas (só se a turma travar)');

    const dicas = [
      ['min 5', 'Informar o IP do servidor na rede Wi-Fi'],
      ['min 10', 'Apontar o endpoint: produto?id=1'],
      ['min 15', "Sugerir testar id=1' e observar o erro de SQL na tela"],
      ['min 18', 'Sugerir o comando básico do SQLMAP com --batch'],
      ['min 22', 'Revelar o nome da tabela-alvo: segredos'],
    ];
    const rowH = 0.92, y0 = 1.6, x0 = 0.6;
    dicas.forEach((it, i) => {
      const y = y0 + i * (rowH + 0.08);
      card(s, { x: x0, y, w: W - 1.2, h: rowH, fill: i % 2 === 0 ? CARD : WHITE });
      badge(s, { x: x0 + 0.25, y: y + 0.15, d: 0.62, fill: RED, iconName: 'FaLightbulb', iconScale: 0.55 });
      s.addText(it[0], {
        x: x0 + 1.1, y, w: 1.3, h: rowH, isTextBox: true,
        fontFace: FONT_MONO, fontSize: 14, bold: true, color: RED, valign: 'middle', margin: 0,
      });
      s.addText(it[1], {
        x: x0 + 2.5, y, w: W - 1.2 - 2.8, h: rowH, isTextBox: true,
        fontFace: FONT_BODY, fontSize: 14, color: BLUE, valign: 'middle', margin: 0,
      });
    });
    footer(s, 15);
  }

  // =======================================================================
  // Slide 16 — Conclusão + Referências
  // =======================================================================
  {
    const s = pres.addSlide();
    bgFill(s, NAVY);
    slideTitle(s, 'Conclusão', { dark: true });

    s.addText(
      [
        { text: 'O SQLMAP automatiza um processo que, feito manualmente, seria lento e sujeito a erros.', options: { bullet: true, color: WHITE, breakLine: true } },
        { text: 'Deve ser usado apenas em ambientes autorizados — pentest, laboratório ou CTF.', options: { bullet: true, color: WHITE, breakLine: true } },
        { text: 'A principal defesa continua sendo simples: prepared statements/ORM, validação de entrada e um WAF como camada extra.', options: { bullet: true, color: WHITE } },
      ],
      {
        x: 0.6, y: 1.5, w: W - 1.2, h: 2.3, isTextBox: true,
        fontFace: FONT_BODY, fontSize: 16, valign: 'top', margin: 0, paraSpaceAfter: 10,
      }
    );

    card(s, { x: 0.6, y: 4.1, w: W - 1.2, h: 2.6, fill: '16203A', line: '2A3A66' });
    s.addText('Referências', {
      x: 0.95, y: 4.3, w: W - 1.9, h: 0.4, isTextBox: true,
      fontFace: FONT_HEAD, fontSize: 16, bold: true, color: WHITE, margin: 0,
    });
    s.addText(
      [
        { text: 'sqlmap.org — site e documentação oficial', options: { breakLine: true } },
        { text: 'github.com/sqlmapproject/sqlmap — código-fonte e changelog', options: { breakLine: true } },
        { text: 'owasp.org — OWASP Top 10 (A03:2021 – Injection)', options: { breakLine: true } },
        { text: 'owasp.org — OWASP SQL Injection Prevention Cheat Sheet', options: {} },
      ],
      {
        x: 0.95, y: 4.8, w: W - 1.9, h: 1.7, isTextBox: true,
        fontFace: FONT_MONO, fontSize: 13, color: 'CADCFC', valign: 'top', margin: 0, paraSpaceAfter: 4,
      }
    );
    footer(s, 16, true);
  }

  await pres.writeFile({ fileName: '/home/lmagri/Projects/ADS/2026.2_Seguranca_de_sistemas/2026_09_22/SQLMAP_apresentacao.pptx' });
  console.log('done');
}

main().catch((e) => { console.error(e); process.exit(1); });
