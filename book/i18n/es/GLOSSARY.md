# Glosario y reglas de traducción al español — Volumes I and II

Register: Latin American Spanish (español latinoamericano neutro), clear and plain, as a serious general-reader nonfiction book. Use "ustedes", never "vosotros" or its verb forms. Prefer Latin American vocabulary (computadora, carro only if needed, "papa", "manejar"; avoid Spain-only words such as "ordenador", "coger", "vale"). Short sentences where the English is short. Neutral, precise, no added rhetoric; translate the author's meaning, not word for word. Never add, remove or soften claims. Keep hedges ("about", "reported", "contested", "a reading, not a finding") exactly.

## Hard rules (the build checks these)
1. Keep every HTML tag, attribute, class and nesting exactly. Translate only human-readable text between tags and in `alt`/`title`/`aria-label` attributes. Do not translate class names, ids, `data-*` values or URLs.
2. Keep every `[cite:key]` marker exactly as is, in the same position relative to the sentence it supports.
3. `[scene:id|link text]`: keep `scene:id` exactly; translate only the link text after `|`. `[scene:id]` with no text: keep as is.
4. Keep `<!--SVG:...-->` placeholders exactly where they are.
5. Numbers: Latin American style with a comma for thousands and a point for decimals, exactly as in the English (75,000; 1.5). Percent: "28 por ciento" in prose, "28%" in tables. Dates: "9 de abril de 1948", "noviembre de 1917". Centuries: "el siglo XIX". Money stays in its currency: "$60 millones", "£1 millón". An English "billion" is a thousand million: "$3.8 billion" → "$3,800 millones" (never "billones" for an English billion). An English "trillion" is "un billón" / "billones" in Spanish: "4.2 trillion marks" → "4.2 billones de marcos". "IDF" → "las Fuerzas de Defensa de Israel (FDI)" at first mention, then "las FDI".
6. Quotations: Spanish uses « » or " "; use quotation marks “ ” as in the English. Translate the meaning; if a quoted phrase is a famous English/Hebrew/German title, give the Spanish and keep the original in parentheses the first time in that file, e.g. *El Estado judío* (Der Judenstaat).
7. Book, newspaper and law titles: use the established Spanish title if one exists, otherwise translate, original in parentheses at first mention in each file.
8. People's names: keep the standard Spanish spellings (Teodoro Herzl → Theodor Herzl stays Theodor Herzl; Arabic names in their usual Latin forms: Yusuf Diya al-Khalidi, Izz ad-Din al-Qassam, Hajj Amin al-Husseini).
9. "Sources:" → "Fuentes:"; "Source:" → "Fuente:".
10. Code: text inside `<pre>` is program code. Leave it exactly as is (you may translate only `//` and `/* */` comments inside it). A short `<code>` element is program code only if it holds an identifier or code (camelCase, `objc_msgSend`, `method_exchangeImplementations`); a `<code>` label made of ordinary English words (for example a caption inside a figure) is reader-visible text: translate it.
11. Arrows and direction: Spanish reads left to right, so keep → as in the English.

## Terms
| English | Spanish |
|---|---|
| The Baseline (Volume I title) | La línea de base |
| The Ground Before the Flag | La tierra antes de la bandera |
| The Road to 1948 (Volume II title) | El camino a 1948 |
| The Stages That Built a State | Las etapas que construyeron un Estado |
| The Israel Architecture (series) | La arquitectura de Israel |
| Library of Truth | Biblioteca de la Verdad |
| Zionism / Zionist | sionismo / sionista |
| Zionism is not Judaism | El sionismo no es el judaísmo |
| Judaism / Jews / Jewish | judaísmo / judíos / judío |
| antisemitism / antisemitic | antisemitismo / antisemita |
| Semitic / Semitic languages | semita (semítico for languages) / lenguas semíticas |
| Ashkenazi / Sephardi / Mizrahi | asquenazí / sefardí / mizrají |
| Beta Israel | Beta Israel (judíos etíopes) |
| Nakba | la Nakba (la catástrofe) at first mention, then la Nakba |
| Mandate (British) / Mandatory Palestine | el Mandato (británico) / la Palestina del Mandato |
| Balfour Declaration | la Declaración Balfour |
| League of Nations | la Sociedad de Naciones |
| White Paper | el Libro Blanco |
| Partition Plan / Resolution 181 | el Plan de Partición / la Resolución 181 |
| Yishuv / Old Yishuv / New Yishuv | el Yishuv / el Viejo Yishuv / el Nuevo Yishuv |
| aliyah / First Aliyah | la aliá / la Primera Aliá |
| Haganah / Irgun / Lehi / Palmach | la Haganá / el Irgún / el Lehi / el Palmaj |
| Jewish Agency | la Agencia Judía |
| Jewish National Fund (JNF) | el Fondo Nacional Judío (FNJ) |
| Histadrut | la Histadrut |
| Knesset | la Knéset |
| Law of Return | la Ley del Retorno |
| Absentees' Property Law | la Ley de Propiedad de Ausentes |
| right of return | el derecho al retorno |
| armistice / Green Line | el armisticio / la Línea Verde |
| West Bank / Gaza Strip / East Jerusalem | Cisjordania / la Franja de Gaza / Jerusalén Este |
| occupied territories | los territorios ocupados |
| settlement / settlers | asentamiento / colonos |
| Western Wall | el Muro Occidental (Muro de las Lamentaciones) at first mention |
| Temple Mount / Haram al-Sharif | el Monte del Templo / Haram al-Sharif (Explanada de las Mezquitas) |
| PLO / Palestinian Authority | la OLP / la Autoridad Palestina |
| Ottoman Empire / the Porte | el Imperio otomano / la Sublime Puerta |
| Holocaust | el Holocausto |
| apartheid / genocide / ethnic cleansing | apartheid / genocidio / limpieza étnica |
| Christian Zionism / dispensationalism | sionismo cristiano / dispensacionalismo |
| Restorationism | restauracionismo |
| IHRA definition | la definición de la IHRA (Alianza Internacional para el Recuerdo del Holocausto) |
| Genesis / Table of Nations | el Génesis / la Tabla de las Naciones |
| Shem / Ham / Japheth | Sem / Cam / Jafet |
| Levant / Canaan | el Levante / Canaán |
| Keren Hayesod | Keren Hayesod (Fondo de Fundación) |
| Jewish Colonization Association / PICA | Asociación de Colonización Judía (JCA) / PICA |
| Uganda Scheme / Peel Commission / UNSCOP | el Plan Uganda / la Comisión Peel / la UNSCOP |
| Plan Dalet / Biltmore Program / Transfer Agreement (Haavara) | el Plan Dalet / el Programa Biltmore / el Acuerdo de Transferencia (Haavara) |
| Sykes–Picot / McMahon–Hussein correspondence | Sykes-Picot / la correspondencia Husayn-McMahon |
| Lovers of Zion / Hovevei Zion | los Amantes de Sion (Hovevei Zion) |
| Pale of Settlement | la Zona de Asentamiento |
| Alliance Israélite Universelle | la Alianza Israelita Universal (Alliance Israélite Universelle) |
| other volumes of the library (e.g. The Hamas Architecture) | Spanish title with the English in parentheses: *La arquitectura de Hamás* (The Hamas Architecture) |
| Stage One … Stage Seven / Prelude / Appendix | Etapa uno … Etapa siete / Preludio / Apéndice |
| Conceive / Secure / Build / Pivot to America / Execute / Consolidate and Account | Concebir / Asegurar / Construir / El giro hacia Estados Unidos / Ejecutar / Consolidar y rendir cuentas |
| the standing reading / the record reading | la lectura por posición / la lectura por registro |
| on time / ever | a tiempo / alguna vez |
| money alone | solo el dinero |
| network map | mapa de red |
| verdict | veredicto |
| record / the documented record | el registro / el registro documentado |
| reading (as in "a reading, not a finding") | una lectura, no un hallazgo |
| status as of | situación a |
| The Short Version | La versión corta |
| Words to know | Palabras clave |
| What is often said / What the record shows | Lo que se suele decir / Lo que muestra el registro |
| What is still argued | Lo que aún se discute |

Site and handles stay as they are: www.1948scam.com, TikTok @chosenron13, Instagram @chosen.ron13.
