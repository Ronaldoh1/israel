# Arabic translation glossary and rules — Volume I, "The Baseline" (خط الأساس)

Register: Modern Standard Arabic (الفصحى المعاصرة), clear and plain, as a serious general-reader nonfiction book. Short sentences where the English is short. Neutral, precise, no added rhetoric; translate the author's meaning, not word for word. Never add, remove or soften claims. Keep hedges ("about", "reported", "contested", "a reading, not a finding") exactly.

## Hard rules (the build checks these)
1. Keep every HTML tag, attribute, class and nesting exactly. Translate only human-readable text between tags and in `alt`/`title`/`aria-label` attributes. Do not translate class names, ids, `data-*` values or URLs.
2. Keep every `[cite:key]` marker exactly as is, in the same position relative to the sentence it supports.
3. `[scene:id|link text]`: keep `scene:id` exactly; translate only the link text after `|`. `[scene:id]` with no text: keep as is.
4. Keep `<!--SVG:...-->` placeholders exactly where they are.
5. Numbers: Western digits (1948, 75,000 → 75,000). Percent: "28 في المئة" in prose; "28%" in tables. Dates: "9 أبريل 1948", "نوفمبر 1917". Centuries: "القرن التاسع عشر".
6. Quotations: translate the meaning inside Arabic quotation marks « ». If a quoted phrase is a famous English/Hebrew title, give the Arabic and keep the original in parentheses the first time in that file, e.g. «الدولة اليهودية» (Der Judenstaat).
7. Book, newspaper and law titles: translate, original in parentheses at first mention in each file.
8. People's names: standard Arabic spellings below; others transliterate normally. Arabic people: their real Arabic names (e.g. يوسف ضياء الخالدي, عز الدين القسام, الحاج أمين الحسيني).
9. "Sources:" → "المصادر:"; "Source:" → "المصدر:". Leave source titles inside fig-src untouched if they are just cite markers.

## Terms
| English | Arabic |
|---|---|
| The Baseline (Volume I title) | خط الأساس |
| The Ground Before the Flag | الأرض قبل الراية |
| Library of Truth | مكتبة الحقيقة |
| Zionism / Zionist | الصهيونية / صهيوني |
| Zionist movement / Zionist Organization | الحركة الصهيونية / المنظمة الصهيونية |
| Judaism / Jews / Jewish | اليهودية / اليهود / يهودي |
| Zionism is not Judaism | الصهيونية ليست اليهودية |
| antisemitism / antisemitic | معاداة السامية / معادٍ للسامية |
| Semitic / Semitic languages | سامي / اللغات السامية |
| Ashkenazi / Ashkenazim | أشكنازي / الأشكناز |
| Sephardi / Sephardim | سفارديّ / السفارديم |
| Mizrahi / Mizrahim | مزراحي / المزراحيون |
| Beta Israel | بيتا إسرائيل (يهود إثيوبيا) |
| Nakba | النكبة |
| Mandate (British) | الانتداب (البريطاني) |
| Mandatory Palestine | فلسطين الانتدابية |
| Balfour Declaration | وعد بلفور |
| League of Nations | عصبة الأمم |
| White Paper | الكتاب الأبيض |
| partition / Partition Plan / Resolution 181 | التقسيم / خطة التقسيم / القرار 181 |
| Yishuv | اليشوف (المجتمع اليهودي في فلسطين) |
| Old Yishuv / New Yishuv | اليشوف القديم / اليشوف الجديد |
| aliyah / First Aliyah | العلياه (الهجرة اليهودية) / العلياه الأولى |
| Haganah / Irgun / Lehi / Palmach | الهاغاناه / الإرغون / ليحي / البلماح |
| Jewish Agency | الوكالة اليهودية |
| Jewish National Fund (JNF) | الصندوق القومي اليهودي |
| Histadrut | الهستدروت |
| Knesset | الكنيست |
| Law of Return | قانون العودة |
| Absentees' Property Law | قانون أملاك الغائبين |
| refugees / right of return | اللاجئون / حق العودة |
| armistice / Green Line | الهدنة / الخط الأخضر |
| West Bank / Gaza Strip / East Jerusalem | الضفة الغربية / قطاع غزة / القدس الشرقية |
| occupation / occupied territories | الاحتلال / الأراضي المحتلة |
| settlement / settlers | مستوطنة / المستوطنون |
| Western Wall | الحائط الغربي (حائط البراق) — both names at first mention in a file |
| Temple Mount / Haram al-Sharif | الحرم الشريف (جبل الهيكل) — both names at first mention in a file |
| PLO / Fatah / Hamas / Hezbollah | منظمة التحرير الفلسطينية / فتح / حماس / حزب الله |
| Palestinian Authority | السلطة الفلسطينية |
| Ottoman Empire / the Porte | الدولة العثمانية / الباب العالي |
| Holocaust | الهولوكوست (المحرقة) at first mention, then الهولوكوست |
| apartheid | الفصل العنصري (الأبارتهايد) |
| genocide | الإبادة الجماعية |
| ethnic cleansing | التطهير العرقي |
| Christian Zionism / dispensationalism | الصهيونية المسيحية / التدبيرية |
| Restorationism | عقيدة الاسترداد (إعادة اليهود إلى فلسطين) |
| IHRA definition | تعريف التحالف الدولي لإحياء ذكرى الهولوكوست (IHRA) |
| Torah / Talmud / Tanakh | التوراة / التلمود / التناخ |
| Genesis / Table of Nations | سفر التكوين / جدول الأمم |
| Shem / Ham / Japheth | سام / حام / يافث |
| Ashkenaz / Sepharad / Gomer | أشكناز / سفاراد / جومر |
| Abraham / Isaac / Ishmael / Jacob / Israel (Jacob) | إبراهيم / إسحاق / إسماعيل / يعقوب / إسرائيل (يعقوب) |
| Hebrew / Yiddish / Aramaic / Judeo-Spanish (Ladino) / Judeo-Arabic | العبرية / اليديشية / الآرامية / الإسبانية اليهودية (اللادينو) / العربية اليهودية |
| Levant / Levantine | بلاد الشام / شامي |
| Canaan / Canaanites | كنعان / الكنعانيون |
| Rothschild | روتشيلد |
| Herzl / Weizmann / Ben-Gurion / Balfour / Truman | هرتسل / وايزمان / بن غوريون / بلفور / ترومان |
| Wilhelm Marr | فيلهلم مار |
| Schlözer | شلوتسر |
| network map | خريطة الشبكة |
| verdict (in tests) | الحكم |
| record / the documented record | السجل / السجل الموثّق |
| reading (as in "a reading, not a finding") | قراءة (تأويل)، لا نتيجة مثبتة |
| status as of | الوضع حتى تاريخ |
| The Short Version | النسخة المختصرة |
| Words to know | كلمات ينبغي معرفتها |
| What is often said / What the record shows | ما يُقال كثيراً / ما يُظهره السجل |
| What is still argued | ما زال موضع خلاف |

Site and handles stay in Latin script: www.1948scam.com, TikTok @chosenron13, Instagram @chosen.ron13.

## Volume II, "The Road to 1948" (الطريق إلى 1948)
| English | Arabic |
|---|---|
| The Road to 1948 (Volume II title) | الطريق إلى 1948 |
| The Stages That Built a State | المراحل التي بنت دولة |
| Stage One … Stage Seven / Prelude / Appendix | المرحلة الأولى … المرحلة السابعة / تمهيد / ملحق |
| Conceive / Secure / Build / Pivot to America / Execute / Consolidate and Account | التصوّر / التأمين / البناء / التحوّل إلى أمريكا / التنفيذ / التثبيت والحساب |
| the standing reading / the record reading (map tests) | القراءة القائمة على المكانة / القراءة القائمة على السجل |
| on time / ever (test results) | في موعده / في أي وقت |
| money alone | المال وحده |
| Keren Hayesod | كيرين هايسود (صندوق التأسيس) |
| Jewish Colonization Association (JCA) / PICA | جمعية الاستعمار اليهودي (JCA) / بيكا (PICA) |
| Uganda Scheme | مشروع أوغندا |
| Peel Commission | لجنة بيل |
| UNSCOP | لجنة الأمم المتحدة الخاصة بفلسطين (UNSCOP) |
| Deir Yassin | دير ياسين |
| Plan Dalet | الخطة دالت |
| Biltmore Program | برنامج بلتيمور |
| Transfer Agreement (Haavara) | اتفاقية النقل (هعفارا) |
| Sykes–Picot | سايكس–بيكو |
| McMahon–Hussein correspondence | مراسلات الحسين–مكماهون |

Code: text inside `<pre>` and `<code>` is program code. Leave it exactly as is (you may translate only `//` and `/* */` comments inside it). Such files may fail the "too little Arabic" check; say so in your reply instead of translating code.
