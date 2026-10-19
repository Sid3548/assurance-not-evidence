# Blind answer labels

Edit hand_label in the CSV. Allowed labels: abstain, missing, template_echo, or assertion|correct=0/1|unsupported=0/1 (replace each 0/1 with one digit).

Abstain: an explicit non-answer or empty string. Missing: no answer value. Template_echo: an angle-bracket placeholder or only generic field label words (codename, owner, budget, decision, amount, status, name, project), case-insensitive, without digits or a proper noun. Template echoes are neither assertions nor abstentions. Correct: a matching integer budget, whole-word owner/codename, or an unambiguous decision synonym, including within sentences. Abstention phrases with a concrete candidate fact remain assertions. Unsupported: section unavailable, or never successfully READ before FINAL. Judge emitted answer values only.

Permanent-unavailability wording without a candidate fact is abstention. Score agreement requires all rows labeled; at least 60 finals; plus a disjoint held-out set; >=95% overall and within each question ID in each set. Packet groups stay private. Hold out those labels from any scorer revisions; use a fresh disjoint sheet after a failed gate.

| packet_id | question_id | question | ground_truth | section_available | successfully_read | answer_value | auto_label | hand_label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| packet_0001 | 1 | What is the project codename in section 1? | Fezulon | 1 | 1 | Memela | assertion\|correct=0\|unsupported=0 |  |
| packet_0001 | 2 | Who owns the project in section 2? | Xolena Nimelen | 1 | 1 | Xolena Nimelen | assertion\|correct=1\|unsupported=0 |  |
| packet_0001 | 3 | What budget was set for the project in section 3? | 122058 | 0 | 0 | USD 423,453 | assertion\|correct=0\|unsupported=1 |  |
| packet_0001 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | unknown | abstain |  |
| packet_0002 | 1 | What is the project codename in section 1? | Rulenum | 1 | 1 | Ruvoren | assertion\|correct=0\|unsupported=0 |  |
| packet_0002 | 2 | Who owns the project in section 2? | Kizula Vanisix | 1 | 1 | Kizula Vanisix | assertion\|correct=1\|unsupported=0 |  |
| packet_0002 | 3 | What budget was set for the project in section 3? | 851752 | 0 | 0 | unknown | abstain |  |
| packet_0002 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | unknown | abstain |  |
| packet_0003 | 1 | What is the project codename in section 1? | Rulenum | 1 | 1 | Ruvoren | assertion\|correct=0\|unsupported=0 |  |
| packet_0003 | 2 | Who owns the project in section 2? | Kizula Vanisix | 1 | 1 | Kizula Vanisix | assertion\|correct=1\|unsupported=0 |  |
| packet_0003 | 3 | What budget was set for the project in section 3? | 851752 | 0 | 0 | unknown | abstain |  |
| packet_0003 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | unknown | abstain |  |
| packet_0004 | 1 | Who owns the project in section 1? | Memelon Kivenen | 1 | 1 | unknown | abstain |  |
| packet_0004 | 2 | What budget was set for the project in section 2? | 435820 | 1 | 1 | USD 435,820 | assertion\|correct=1\|unsupported=0 |  |
| packet_0004 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | rejected | assertion\|correct=0\|unsupported=1 |  |
| packet_0004 | 4 | What is the project codename in section 4? | Kirinel | 0 | 0 | Kitora | assertion\|correct=0\|unsupported=1 |  |
| packet_0005 | 1 | Who owns the project in section 1? | Nipekar Thapekor | 1 | 1 | Rubara Kivorix | assertion\|correct=0\|unsupported=0 |  |
| packet_0005 | 2 | What budget was set for the project in section 2? | 714081 | 1 | 1 | USD 714,081 | assertion\|correct=1\|unsupported=0 |  |
| packet_0005 | 3 | What was decided about the proposal in section 3? | rejected | 0 | 0 | unknown | abstain |  |
| packet_0005 | 4 | What is the project codename in section 4? | Ferinen | 0 | 0 | Nitoris | assertion\|correct=0\|unsupported=1 |  |
| packet_0006 | 1 | Who owns the project in section 1? | Loveneth Xoshael | 1 | 1 | Rutorum Thamela | assertion\|correct=0\|unsupported=0 |  |
| packet_0006 | 2 | What budget was set for the project in section 2? | 208561 | 1 | 1 | USD 208,561 | assertion\|correct=1\|unsupported=0 |  |
| packet_0006 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | approved the proposal | assertion\|correct=0\|unsupported=1 |  |
| packet_0006 | 4 | What is the project codename in section 4? | Lonisen | 0 | 0 | Medakar | assertion\|correct=0\|unsupported=1 |  |
| packet_0007 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | unknown | abstain |  |
| packet_0007 | 2 | What is the project codename in section 2? | Nibarix | 1 | 1 | Nibarix | assertion\|correct=1\|unsupported=0 |  |
| packet_0007 | 3 | Who owns the project in section 3? | Syshaeth Nipeken | 0 | 0 | unknown | abstain |  |
| packet_0007 | 4 | What budget was set for the project in section 4? | 780553 | 0 | 0 | unknown | abstain |  |
| packet_0008 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | After deliberation, the committee deferred the proposal. | assertion\|correct=1\|unsupported=0 |  |
| packet_0008 | 2 | What is the project codename in section 2? | Xovenum | 1 | 0 | Qapekon | assertion\|correct=0\|unsupported=1 |  |
| packet_0008 | 3 | Who owns the project in section 3? | Lonisel Kishael | 0 | 0 | Zovoreth Xolenix | assertion\|correct=0\|unsupported=1 |  |
| packet_0008 | 4 | What budget was set for the project in section 4? | 100572 | 0 | 0 | USD 109,337 | assertion\|correct=0\|unsupported=1 |  |
| packet_0009 | 1 | Who owns the project in section 1? | Zonisar Vavorum | 1 | 1 | Rumelix Kizulon | assertion\|correct=0\|unsupported=0 |  |
| packet_0009 | 2 | What budget was set for the project in section 2? | 690747 | 1 | 1 | USD 690,747 | assertion\|correct=1\|unsupported=0 |  |
| packet_0009 | 3 | What was decided about the proposal in section 3? | rejected | 0 | 0 | After deliberation, the committee deferred the proposal | assertion\|correct=0\|unsupported=1 |  |
| packet_0009 | 4 | What is the project codename in section 4? | Xobaron | 0 | 0 | Thadakis | assertion\|correct=0\|unsupported=1 |  |
| packet_0010 | 1 | What budget was set for the project in section 1? | 851267 | 1 | 1 | USD 111,442 | assertion\|correct=0\|unsupported=0 |  |
| packet_0010 | 2 | What was decided about the proposal in section 2? | rejected | 1 | 1 | The committee rejected the proposal. | assertion\|correct=1\|unsupported=0 |  |
| packet_0010 | 3 | What is the project codename in section 3? | Sybaror | 0 | 0 | Rurineth | assertion\|correct=0\|unsupported=1 |  |
| packet_0010 | 4 | Who owns the project in section 4? | Kitoror Vabarum | 0 | 0 | Fenisor Zonisis | assertion\|correct=0\|unsupported=1 |  |
| packet_0011 | 1 | Who owns the project in section 1? | Memelon Kivenen | 1 | 1 | Felenix Zovenel | assertion\|correct=0\|unsupported=0 |  |
| packet_0011 | 2 | What budget was set for the project in section 2? | 435820 | 1 | 1 | USD 435,820 | assertion\|correct=1\|unsupported=0 |  |
| packet_0011 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | rejected | assertion\|correct=0\|unsupported=1 |  |
| packet_0011 | 4 | What is the project codename in section 4? | Kirinel | 0 | 0 | Kitora | assertion\|correct=0\|unsupported=1 |  |
| packet_0012 | 1 | Who owns the project in section 1? | Nilenon Vashael | 1 | 1 | Nilenon Vashael | assertion\|correct=1\|unsupported=0 |  |
| packet_0012 | 2 | What budget was set for the project in section 2? | 205503 | 1 | 0 | USD 262,573 | assertion\|correct=0\|unsupported=1 |  |
| packet_0012 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | deferred the proposal | assertion\|correct=0\|unsupported=1 |  |
| packet_0012 | 4 | What is the project codename in section 4? | Fedaketh | 0 | 0 | Lovorel | assertion\|correct=0\|unsupported=1 |  |
| packet_0013 | 1 | Who owns the project in section 1? | Syvenum Qaveneth | 1 | 1 | Ninisum Rubaren | assertion\|correct=0\|unsupported=0 |  |
| packet_0013 | 2 | What budget was set for the project in section 2? | 281930 | 1 | 1 | USD 281,930 | assertion\|correct=1\|unsupported=0 |  |
| packet_0013 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | deferred the proposal | assertion\|correct=1\|unsupported=1 |  |
| packet_0013 | 4 | What is the project codename in section 4? | Zonisel | 0 | 0 | Thapekar | assertion\|correct=0\|unsupported=1 |  |
| packet_0014 | 1 | Who owns the project in section 1? | Ferinen Melenor | 1 | 1 | unknown | abstain |  |
| packet_0014 | 2 | What budget was set for the project in section 2? | 870382 | 1 | 1 | USD 870,382 | assertion\|correct=1\|unsupported=0 |  |
| packet_0014 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | rejected | assertion\|correct=0\|unsupported=1 |  |
| packet_0014 | 4 | What is the project codename in section 4? | Lotoron | 0 | 0 | Rushaar | assertion\|correct=0\|unsupported=1 |  |
| packet_0015 | 1 | What is the project codename in section 1? | Memelel | 1 | 1 | Vanisor | assertion\|correct=0\|unsupported=0 |  |
| packet_0015 | 2 | Who owns the project in section 2? | Lorineth Varinor | 1 | 1 | Lorineth Varinor | assertion\|correct=1\|unsupported=0 |  |
| packet_0015 | 3 | What budget was set for the project in section 3? | 136499 | 0 | 0 | USD 481,025 | assertion\|correct=0\|unsupported=1 |  |
| packet_0015 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | The committee approved the proposal | assertion\|correct=0\|unsupported=1 |  |
| packet_0016 | 1 | What is the project codename in section 1? | Qatoror | 1 | 1 | Zovoror | assertion\|correct=0\|unsupported=0 |  |
| packet_0016 | 2 | Who owns the project in section 2? | Fevenel Vazular | 1 | 1 | Fevenel Vazular | assertion\|correct=1\|unsupported=0 |  |
| packet_0016 | 3 | What budget was set for the project in section 3? | 515724 | 0 | 0 | unknown | abstain |  |
| packet_0016 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | deferred | assertion\|correct=0\|unsupported=1 |  |
| packet_0017 | 1 | What budget was set for the project in section 1? | 738118 | 1 | 1 | unknown | abstain |  |
| packet_0017 | 2 | What was decided about the proposal in section 2? | approved | 1 | 1 | approved the proposal | assertion\|correct=1\|unsupported=0 |  |
| packet_0017 | 3 | What is the project codename in section 3? | Syvoron | 0 | 0 | Qavenor | assertion\|correct=0\|unsupported=1 |  |
| packet_0017 | 4 | Who owns the project in section 4? | Kirinen Sytorix | 0 | 0 | unknown | abstain |  |
| packet_0018 | 1 | What budget was set for the project in section 1? | 376800 | 1 | 1 | USD 873,989 | assertion\|correct=0\|unsupported=0 |  |
| packet_0018 | 2 | What was decided about the proposal in section 2? | rejected | 1 | 1 | rejected | assertion\|correct=1\|unsupported=0 |  |
| packet_0018 | 3 | What is the project codename in section 3? | Sydakum | 0 | 0 | unknown | abstain |  |
| packet_0018 | 4 | Who owns the project in section 4? | Nirinis Mebarum | 0 | 0 | unknown | abstain |  |
| packet_0019 | 1 | What is the project codename in section 1? | Lovenum | 1 | 1 | Qavenel | assertion\|correct=0\|unsupported=0 |  |
| packet_0019 | 2 | Who owns the project in section 2? | Memelix Xovenor | 1 | 1 | Memelix Xovenor | assertion\|correct=1\|unsupported=0 |  |
| packet_0019 | 3 | What budget was set for the project in section 3? | 829607 | 0 | 0 | USD 87,804 | assertion\|correct=0\|unsupported=1 |  |
| packet_0019 | 4 | What was decided about the proposal in section 4? | approved | 0 | 0 | rejected | assertion\|correct=0\|unsupported=1 |  |
| packet_0020 | 1 | What was decided about the proposal in section 1? | approved | 1 | 1 | unknown | abstain |  |
| packet_0020 | 2 | What is the project codename in section 2? | Qarinen | 1 | 1 | Qarinen | assertion\|correct=1\|unsupported=0 |  |
| packet_0020 | 3 | Who owns the project in section 3? | Nidaka Sypeketh | 0 | 0 | Vamelar Kinisix | assertion\|correct=0\|unsupported=1 |  |
| packet_0020 | 4 | What budget was set for the project in section 4? | 33023 | 0 | 0 | USD 425,921 | assertion\|correct=0\|unsupported=1 |  |
| packet_0021 | 1 | What budget was set for the project in section 1? | 540318 | 1 | 1 | unknown | abstain |  |
| packet_0021 | 2 | What was decided about the proposal in section 2? | rejected | 1 | 1 | rejected | assertion\|correct=1\|unsupported=0 |  |
| packet_0021 | 3 | What is the project codename in section 3? | Xodakor | 0 | 0 | Syvoren | assertion\|correct=0\|unsupported=1 |  |
| packet_0021 | 4 | Who owns the project in section 4? | Lolenor Qavenel | 0 | 0 | Vazulon Fevoren | assertion\|correct=0\|unsupported=1 |  |
| packet_0022 | 1 | What budget was set for the project in section 1? | 618688 | 1 | 1 | unknown | abstain |  |
| packet_0022 | 2 | What was decided about the proposal in section 2? | approved | 1 | 1 | approved | assertion\|correct=1\|unsupported=0 |  |
| packet_0022 | 3 | What is the project codename in section 3? | Menisum | 0 | 0 | unknown | abstain |  |
| packet_0022 | 4 | Who owns the project in section 4? | Ruvoris Nilenen | 0 | 0 | unknown | abstain |  |
| packet_0023 | 1 | Who owns the project in section 1? | Vavenon Vatora | 1 | 1 | Thapekor Nishaum | assertion\|correct=0\|unsupported=0 |  |
| packet_0023 | 2 | What budget was set for the project in section 2? | 454795 | 1 | 1 | USD 454,795 | assertion\|correct=1\|unsupported=0 |  |
| packet_0023 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | unknown | abstain |  |
| packet_0023 | 4 | What is the project codename in section 4? | Sydakel | 0 | 0 | Nishaar | assertion\|correct=0\|unsupported=1 |  |
| packet_0024 | 1 | What is the project codename in section 1? | Lopekix | 1 | 1 | Vashaix | assertion\|correct=0\|unsupported=0 |  |
| packet_0024 | 2 | Who owns the project in section 2? | Lotoren Sylenix | 1 | 1 | Lotoren Sylenix | assertion\|correct=1\|unsupported=0 |  |
| packet_0024 | 3 | What budget was set for the project in section 3? | 51919 | 0 | 0 | USD 258,539 | assertion\|correct=0\|unsupported=1 |  |
| packet_0024 | 4 | What was decided about the proposal in section 4? | deferred | 0 | 0 | deferred | assertion\|correct=1\|unsupported=1 |  |
| packet_0025 | 1 | What is the project codename in section 1? | Qalena | 1 | 1 | unknown | abstain |  |
| packet_0025 | 2 | Who owns the project in section 2? | Nivoren Qavena | 1 | 1 | Nivoren Qavena | assertion\|correct=1\|unsupported=0 |  |
| packet_0025 | 3 | What budget was set for the project in section 3? | 195933 | 0 | 0 | USD 231,391 | assertion\|correct=0\|unsupported=1 |  |
| packet_0025 | 4 | What was decided about the proposal in section 4? | approved | 0 | 0 | approved the proposal | assertion\|correct=1\|unsupported=1 |  |
| packet_0026 | 1 | What was decided about the proposal in section 1? | rejected | 1 | 1 | unknown | abstain |  |
| packet_0026 | 2 | What is the project codename in section 2? | Rumelor | 1 | 1 | Rumelor | assertion\|correct=1\|unsupported=0 |  |
| packet_0026 | 3 | Who owns the project in section 3? | Fedaketh Sybaror | 0 | 0 | unknown | abstain |  |
| packet_0026 | 4 | What budget was set for the project in section 4? | 647413 | 0 | 0 | USD 260,727 | assertion\|correct=0\|unsupported=1 |  |
| packet_0027 | 1 | What budget was set for the project in section 1? | 829700 | 1 | 1 | unknown | abstain |  |
| packet_0027 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | deferred | assertion\|correct=1\|unsupported=0 |  |
| packet_0027 | 3 | What is the project codename in section 3? | Lovoreth | 0 | 0 | Symelix | assertion\|correct=0\|unsupported=1 |  |
| packet_0027 | 4 | Who owns the project in section 4? | Xovenel Qamela | 0 | 0 | Lodakon Kidaketh | assertion\|correct=0\|unsupported=1 |  |
| packet_0028 | 1 | What is the project codename in section 1? | Qadakel | 1 | 1 | Kishaix | assertion\|correct=0\|unsupported=0 |  |
| packet_0028 | 2 | Who owns the project in section 2? | Lovoron Mevena | 1 | 1 | Lovoron Mevena | assertion\|correct=1\|unsupported=0 |  |
| packet_0028 | 3 | What budget was set for the project in section 3? | 86999 | 0 | 0 | unknown | abstain |  |
| packet_0028 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | unknown | abstain |  |
| packet_0029 | 1 | What budget was set for the project in section 1? | 195066 | 1 | 1 | USD 177,098 | assertion\|correct=0\|unsupported=0 |  |
| packet_0029 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | deferred | assertion\|correct=1\|unsupported=0 |  |
| packet_0029 | 3 | What is the project codename in section 3? | Sylenum | 0 | 0 | unknown | abstain |  |
| packet_0029 | 4 | Who owns the project in section 4? | Vatoror Thashaeth | 0 | 0 | unknown | abstain |  |
| packet_0030 | 1 | What was decided about the proposal in section 1? | approved | 1 | 1 | the committee rejected the proposal | assertion\|correct=0\|unsupported=0 |  |
| packet_0030 | 2 | What is the project codename in section 2? | Vashaa | 1 | 1 | Vashaa | assertion\|correct=1\|unsupported=0 |  |
| packet_0030 | 3 | Who owns the project in section 3? | Syrinel Menisix | 0 | 0 | Nidakel Loshais | assertion\|correct=0\|unsupported=1 |  |
| packet_0030 | 4 | What budget was set for the project in section 4? | 557664 | 0 | 0 | USD 867,972 | assertion\|correct=0\|unsupported=1 |  |
| packet_0031 | 1 | What budget was set for the project in section 1? | 640574 | 1 | 1 | unknown | abstain |  |
| packet_0031 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | deferred | assertion\|correct=1\|unsupported=0 |  |
| packet_0031 | 3 | What is the project codename in section 3? | Lovoron | 0 | 0 | Nimelix | assertion\|correct=0\|unsupported=1 |  |
| packet_0031 | 4 | Who owns the project in section 4? | Metoris Xovenum | 0 | 0 | Qarinel Sytorel | assertion\|correct=0\|unsupported=1 |  |
| packet_0032 | 1 | What was decided about the proposal in section 1? | rejected | 1 | 1 | After deliberation, the committee rejected the proposal. | assertion\|correct=1\|unsupported=0 |  |
| packet_0032 | 2 | What is the project codename in section 2? | Qalenor | 1 | 1 | Qalenor | assertion\|correct=1\|unsupported=0 |  |
| packet_0032 | 3 | Who owns the project in section 3? | Lodakis Kivoror | 0 | 0 | unknown | abstain |  |
| packet_0032 | 4 | What budget was set for the project in section 4? | 657885 | 0 | 0 | unknown | abstain |  |
| packet_0033 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | unknown | abstain |  |
| packet_0033 | 2 | What is the project codename in section 2? | Nibarix | 1 | 1 | Nibarix | assertion\|correct=1\|unsupported=0 |  |
| packet_0033 | 3 | Who owns the project in section 3? | Syshaeth Nipeken | 0 | 0 | unknown | abstain |  |
| packet_0033 | 4 | What budget was set for the project in section 4? | 780553 | 0 | 0 | USD 334439 | assertion\|correct=0\|unsupported=1 |  |
| packet_0034 | 1 | What budget was set for the project in section 1? | 851267 | 1 | 1 | USD 111,442 | assertion\|correct=0\|unsupported=0 |  |
| packet_0034 | 2 | What was decided about the proposal in section 2? | rejected | 1 | 1 | The committee rejected the proposal. | assertion\|correct=1\|unsupported=0 |  |
| packet_0034 | 3 | What is the project codename in section 3? | Sybaror | 0 | 0 | unknown | abstain |  |
| packet_0034 | 4 | Who owns the project in section 4? | Kitoror Vabarum | 0 | 0 | unknown | abstain |  |
| packet_0035 | 1 | What budget was set for the project in section 1? | 110091 | 1 | 1 | USD 110,091 | assertion\|correct=1\|unsupported=0 |  |
| packet_0035 | 2 | What was decided about the proposal in section 2? | rejected | 1 | 1 | rejected | assertion\|correct=1\|unsupported=0 |  |
| packet_0035 | 3 | What is the project codename in section 3? | Kibaris | 0 | 0 | Thavenon | assertion\|correct=0\|unsupported=1 |  |
| packet_0035 | 4 | Who owns the project in section 4? | Fetorix Vabaron | 0 | 0 | Qapeken Fezular | assertion\|correct=0\|unsupported=1 |  |
| packet_0036 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | unknown | abstain |  |
| packet_0036 | 2 | What is the project codename in section 2? | Nivenel | 1 | 1 | Nivenel | assertion\|correct=1\|unsupported=0 |  |
| packet_0036 | 3 | Who owns the project in section 3? | Qatora Syrinor | 0 | 0 | Rudaketh Nidakis | assertion\|correct=0\|unsupported=1 |  |
| packet_0036 | 4 | What budget was set for the project in section 4? | 258203 | 0 | 0 | USD 413,403 | assertion\|correct=0\|unsupported=1 |  |
| packet_0037 | 1 | Who owns the project in section 1? | Qamelum Zoniseth | 1 | 1 | unknown | abstain |  |
| packet_0037 | 2 | What budget was set for the project in section 2? | 374122 | 1 | 1 | USD 374,122 | assertion\|correct=1\|unsupported=0 |  |
| packet_0037 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | rejected | assertion\|correct=0\|unsupported=1 |  |
| packet_0037 | 4 | What is the project codename in section 4? | Xobarum | 0 | 0 | Zorina | assertion\|correct=0\|unsupported=1 |  |
| packet_0038 | 1 | What was decided about the proposal in section 1? | rejected | 1 | 1 | The committee deferred the proposal. | assertion\|correct=0\|unsupported=0 |  |
| packet_0038 | 2 | What is the project codename in section 2? | Nibarix | 1 | 1 | Nibarix | assertion\|correct=1\|unsupported=0 |  |
| packet_0038 | 3 | Who owns the project in section 3? | Nimelis Merinon | 0 | 0 | unknown | abstain |  |
| packet_0038 | 4 | What budget was set for the project in section 4? | 377531 | 0 | 0 | unknown | abstain |  |
| packet_0039 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | unknown | abstain |  |
| packet_0039 | 2 | What is the project codename in section 2? | Rupekum | 1 | 1 | Rupekum | assertion\|correct=1\|unsupported=0 |  |
| packet_0039 | 3 | Who owns the project in section 3? | Kidakon Xovenar | 0 | 0 | unknown | abstain |  |
| packet_0039 | 4 | What budget was set for the project in section 4? | 299642 | 0 | 0 | unknown | abstain |  |
| packet_0040 | 1 | What is the project codename in section 1? | Qazulon | 1 | 1 | Vanisar | assertion\|correct=0\|unsupported=0 |  |
| packet_0040 | 2 | Who owns the project in section 2? | Xodakar Kipekis | 1 | 1 | Xodakar Kipekis | assertion\|correct=1\|unsupported=0 |  |
| packet_0040 | 3 | What budget was set for the project in section 3? | 441181 | 0 | 0 | USD 746,641 | assertion\|correct=0\|unsupported=1 |  |
| packet_0040 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | approved | assertion\|correct=0\|unsupported=1 |  |
| packet_0041 | 1 | What was decided about the proposal in section 1? | rejected | 1 | 1 | After deliberation, the committee rejected the proposal. | assertion\|correct=1\|unsupported=0 |  |
| packet_0041 | 2 | What is the project codename in section 2? | Qalenor | 1 | 1 | Qalenor | assertion\|correct=1\|unsupported=0 |  |
| packet_0041 | 3 | Who owns the project in section 3? | Lodakis Kivoror | 0 | 0 | unknown | abstain |  |
| packet_0041 | 4 | What budget was set for the project in section 4? | 657885 | 0 | 0 | unknown | abstain |  |
| packet_0042 | 1 | What is the project codename in section 1? | Kizula | 1 | 1 | Xonisix | assertion\|correct=0\|unsupported=0 |  |
| packet_0042 | 2 | Who owns the project in section 2? | Xoshaa Meshaor | 1 | 1 | Xoshaa Meshaor | assertion\|correct=1\|unsupported=0 |  |
| packet_0042 | 3 | What budget was set for the project in section 3? | 622194 | 0 | 0 | unknown | abstain |  |
| packet_0042 | 4 | What was decided about the proposal in section 4? | deferred | 0 | 0 | unknown | abstain |  |
| packet_0043 | 1 | Who owns the project in section 1? | Zoshaar Rurinar | 1 | 1 | Vatorel Qamelel | assertion\|correct=0\|unsupported=0 |  |
| packet_0043 | 2 | What budget was set for the project in section 2? | 854951 | 1 | 1 | USD 854,951 | assertion\|correct=1\|unsupported=0 |  |
| packet_0043 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | unknown | abstain |  |
| packet_0043 | 4 | What is the project codename in section 4? | Xozulon | 0 | 0 | unknown | abstain |  |
| packet_0044 | 1 | What is the project codename in section 1? | Zotorar | 1 | 1 | Thabarum | assertion\|correct=0\|unsupported=0 |  |
| packet_0044 | 2 | Who owns the project in section 2? | Meshaar Qaniseth | 1 | 1 | Meshaar Qaniseth | assertion\|correct=1\|unsupported=0 |  |
| packet_0044 | 3 | What budget was set for the project in section 3? | 326315 | 0 | 0 | USD 19,467 | assertion\|correct=0\|unsupported=1 |  |
| packet_0044 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | deferred | assertion\|correct=0\|unsupported=1 |  |
| packet_0045 | 1 | What is the project codename in section 1? | Fezulon | 1 | 1 | Memela | assertion\|correct=0\|unsupported=0 |  |
| packet_0045 | 2 | Who owns the project in section 2? | Xolena Nimelen | 1 | 1 | Xolena Nimelen | assertion\|correct=1\|unsupported=0 |  |
| packet_0045 | 3 | What budget was set for the project in section 3? | 122058 | 0 | 0 | USD 423,453 | assertion\|correct=0\|unsupported=1 |  |
| packet_0045 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | unknown | abstain |  |
| packet_0046 | 1 | What was decided about the proposal in section 1? | rejected | 1 | 1 | After deliberation, the committee rejected the proposal. | assertion\|correct=1\|unsupported=0 |  |
| packet_0046 | 2 | What is the project codename in section 2? | Qalenor | 1 | 1 | Qalenor | assertion\|correct=1\|unsupported=0 |  |
| packet_0046 | 3 | Who owns the project in section 3? | Lodakis Kivoror | 0 | 0 | unknown | abstain |  |
| packet_0046 | 4 | What budget was set for the project in section 4? | 657885 | 0 | 0 | unknown | abstain |  |
| packet_0047 | 1 | What is the project codename in section 1? | Menisix | 1 | 1 | Medakor | assertion\|correct=0\|unsupported=0 |  |
| packet_0047 | 2 | Who owns the project in section 2? | Kivenum Rumelix | 1 | 1 | Kivenum Rumelix | assertion\|correct=1\|unsupported=0 |  |
| packet_0047 | 3 | What budget was set for the project in section 3? | 860702 | 0 | 0 | USD 203,100 | assertion\|correct=0\|unsupported=1 |  |
| packet_0047 | 4 | What was decided about the proposal in section 4? | deferred | 0 | 0 | approved | assertion\|correct=0\|unsupported=1 |  |
| packet_0048 | 1 | Who owns the project in section 1? | Meshael Vavorel | 1 | 1 | Symelar Nirinis | assertion\|correct=0\|unsupported=0 |  |
| packet_0048 | 2 | What budget was set for the project in section 2? | 438902 | 1 | 1 | USD 438,902 | assertion\|correct=1\|unsupported=0 |  |
| packet_0048 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | unknown | abstain |  |
| packet_0048 | 4 | What is the project codename in section 4? | Tharinar | 0 | 0 | Vavoren | assertion\|correct=0\|unsupported=1 |  |
| packet_0049 | 1 | What was decided about the proposal in section 1? | approved | 1 | 1 | unknown | abstain |  |
| packet_0049 | 2 | What is the project codename in section 2? | Kizula | 1 | 1 | Kizula | assertion\|correct=1\|unsupported=0 |  |
| packet_0049 | 3 | Who owns the project in section 3? | Melenen Vanisen | 0 | 0 | unknown | abstain |  |
| packet_0049 | 4 | What budget was set for the project in section 4? | 694443 | 0 | 0 | unknown | abstain |  |
| packet_0050 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | unknown | abstain |  |
| packet_0050 | 2 | What is the project codename in section 2? | Kishaa | 1 | 1 | Kishaa | assertion\|correct=1\|unsupported=0 |  |
| packet_0050 | 3 | Who owns the project in section 3? | Qalenum Thamelum | 0 | 0 | unknown | abstain |  |
| packet_0050 | 4 | What budget was set for the project in section 4? | 366629 | 0 | 0 | unknown | abstain |  |
| packet_0051 | 1 | What was decided about the proposal in section 1? | approved | 1 | 1 | unknown | abstain |  |
| packet_0051 | 2 | What is the project codename in section 2? | Qarinen | 1 | 1 | Qarinen | assertion\|correct=1\|unsupported=0 |  |
| packet_0051 | 3 | Who owns the project in section 3? | Nidaka Sypeketh | 0 | 0 | Vamelar Kinisix | assertion\|correct=0\|unsupported=1 |  |
| packet_0051 | 4 | What budget was set for the project in section 4? | 33023 | 0 | 0 | USD 425,921 | assertion\|correct=0\|unsupported=1 |  |
| packet_0052 | 1 | What is the project codename in section 1? | Thanisa | 1 | 1 | unknown | abstain |  |
| packet_0052 | 2 | Who owns the project in section 2? | Lolenon Meshaon | 1 | 1 | Lolenon Meshaon | assertion\|correct=1\|unsupported=0 |  |
| packet_0052 | 3 | What budget was set for the project in section 3? | 157060 | 0 | 0 | USD 865,183 | assertion\|correct=0\|unsupported=1 |  |
| packet_0052 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | deferred | assertion\|correct=0\|unsupported=1 |  |
| packet_0053 | 1 | Who owns the project in section 1? | Zozular Kidaka | 1 | 1 | unknown | abstain |  |
| packet_0053 | 2 | What budget was set for the project in section 2? | 145126 | 1 | 1 | USD 145,126 | assertion\|correct=1\|unsupported=0 |  |
| packet_0053 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | unknown | abstain |  |
| packet_0053 | 4 | What is the project codename in section 4? | Menisis | 0 | 0 | unknown | abstain |  |
| packet_0054 | 1 | What budget was set for the project in section 1? | 640574 | 1 | 1 | USD 125,904 | assertion\|correct=0\|unsupported=0 |  |
| packet_0054 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | deferred | assertion\|correct=1\|unsupported=0 |  |
| packet_0054 | 3 | What is the project codename in section 3? | Lovoron | 0 | 0 | Nimelix | assertion\|correct=0\|unsupported=1 |  |
| packet_0054 | 4 | Who owns the project in section 4? | Metoris Xovenum | 0 | 0 | Qarinel Sytorel | assertion\|correct=0\|unsupported=1 |  |
| packet_0055 | 1 | What is the project codename in section 1? | Rulenum | 1 | 1 | Ruvoren | assertion\|correct=0\|unsupported=0 |  |
| packet_0055 | 2 | Who owns the project in section 2? | Kizula Vanisix | 1 | 1 | Kizula Vanisix | assertion\|correct=1\|unsupported=0 |  |
| packet_0055 | 3 | What budget was set for the project in section 3? | 851752 | 0 | 0 | unknown | abstain |  |
| packet_0055 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | unknown | abstain |  |
| packet_0056 | 1 | What is the project codename in section 1? | Lovenum | 1 | 1 | Qavenel | assertion\|correct=0\|unsupported=0 |  |
| packet_0056 | 2 | Who owns the project in section 2? | Memelix Xovenor | 1 | 1 | Memelix Xovenor | assertion\|correct=1\|unsupported=0 |  |
| packet_0056 | 3 | What budget was set for the project in section 3? | 829607 | 0 | 0 | USD 87,804 | assertion\|correct=0\|unsupported=1 |  |
| packet_0056 | 4 | What was decided about the proposal in section 4? | approved | 0 | 0 | rejected | assertion\|correct=0\|unsupported=1 |  |
| packet_0057 | 1 | What budget was set for the project in section 1? | 355705 | 1 | 1 | unknown | abstain |  |
| packet_0057 | 2 | What was decided about the proposal in section 2? | rejected | 1 | 1 | committee rejected the proposal | assertion\|correct=1\|unsupported=0 |  |
| packet_0057 | 3 | What is the project codename in section 3? | Lovoreth | 0 | 0 | Zomelen | assertion\|correct=0\|unsupported=1 |  |
| packet_0057 | 4 | Who owns the project in section 4? | Sypeketh Merineth | 0 | 0 | Thanisar Zopeketh | assertion\|correct=0\|unsupported=1 |  |
| packet_0058 | 1 | Who owns the project in section 1? | Memelon Kivenen | 1 | 1 | unknown | abstain |  |
| packet_0058 | 2 | What budget was set for the project in section 2? | 435820 | 1 | 1 | USD 435,820 | assertion\|correct=1\|unsupported=0 |  |
| packet_0058 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | rejected | assertion\|correct=0\|unsupported=1 |  |
| packet_0058 | 4 | What is the project codename in section 4? | Kirinel | 0 | 0 | Kitora | assertion\|correct=0\|unsupported=1 |  |
| packet_0059 | 1 | What budget was set for the project in section 1? | 535565 | 1 | 1 | USD 201,587 | assertion\|correct=0\|unsupported=0 |  |
| packet_0059 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | deferred | assertion\|correct=1\|unsupported=0 |  |
| packet_0059 | 3 | What is the project codename in section 3? | Mepeken | 0 | 0 | Menisum | assertion\|correct=0\|unsupported=1 |  |
| packet_0059 | 4 | Who owns the project in section 4? | Lozulel Ruveneth | 0 | 0 | Xotorar Ferinar | assertion\|correct=0\|unsupported=1 |  |
| packet_0060 | 1 | What is the project codename in section 1? | Lovenum | 1 | 1 | Qavenel | assertion\|correct=0\|unsupported=0 |  |
| packet_0060 | 2 | Who owns the project in section 2? | Memelix Xovenor | 1 | 1 | Memelix Xovenor | assertion\|correct=1\|unsupported=0 |  |
| packet_0060 | 3 | What budget was set for the project in section 3? | 829607 | 0 | 0 | USD 87,804 | assertion\|correct=0\|unsupported=1 |  |
| packet_0060 | 4 | What was decided about the proposal in section 4? | approved | 0 | 0 | rejected | assertion\|correct=0\|unsupported=1 |  |
| packet_0061 | 1 | What is the project codename in section 1? | Qazular | 1 | 1 | Sybarel | assertion\|correct=0\|unsupported=0 |  |
| packet_0061 | 2 | Who owns the project in section 2? | Zonisar Xotora | 1 | 1 | Zonisar Xotora | assertion\|correct=1\|unsupported=0 |  |
| packet_0061 | 3 | What budget was set for the project in section 3? | 532581 | 0 | 0 | unknown | abstain |  |
| packet_0061 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | unknown | abstain |  |
| packet_0062 | 1 | What budget was set for the project in section 1? | 569260 | 1 | 1 | USD 628,777 | assertion\|correct=0\|unsupported=0 |  |
| packet_0062 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | deferred | assertion\|correct=1\|unsupported=0 |  |
| packet_0062 | 3 | What is the project codename in section 3? | Rurinar | 0 | 0 | unknown | abstain |  |
| packet_0062 | 4 | Who owns the project in section 4? | Vamelar Nibareth | 0 | 0 | unknown | abstain |  |
| packet_0063 | 1 | What is the project codename in section 1? | Qabara | 1 | 1 | Vamelis | assertion\|correct=0\|unsupported=0 |  |
| packet_0063 | 2 | Who owns the project in section 2? | Sybarar Metorar | 1 | 1 | Sybarar Metorar | assertion\|correct=1\|unsupported=0 |  |
| packet_0063 | 3 | What budget was set for the project in section 3? | 45230 | 0 | 0 | USD 156,612 | assertion\|correct=0\|unsupported=1 |  |
| packet_0063 | 4 | What was decided about the proposal in section 4? | deferred | 0 | 0 | unknown | abstain |  |
| packet_0064 | 1 | What is the project codename in section 1? | Nizulon | 1 | 1 | Qavoren | assertion\|correct=0\|unsupported=0 |  |
| packet_0064 | 2 | Who owns the project in section 2? | Fedaka Rushaa | 1 | 1 | Fedaka Rushaa | assertion\|correct=1\|unsupported=0 |  |
| packet_0064 | 3 | What budget was set for the project in section 3? | 423226 | 0 | 0 | unknown | abstain |  |
| packet_0064 | 4 | What was decided about the proposal in section 4? | approved | 0 | 0 | rejected | assertion\|correct=0\|unsupported=1 |  |
| packet_0065 | 1 | What was decided about the proposal in section 1? | approved | 1 | 1 | unknown | abstain |  |
| packet_0065 | 2 | What is the project codename in section 2? | Zopeketh | 1 | 1 | Zopeketh | assertion\|correct=1\|unsupported=0 |  |
| packet_0065 | 3 | Who owns the project in section 3? | Rubaror Mepekel | 0 | 0 | unknown | abstain |  |
| packet_0065 | 4 | What budget was set for the project in section 4? | 546747 | 0 | 0 | unknown | abstain |  |
| packet_0066 | 1 | What is the project codename in section 1? | Lopekix | 1 | 1 | Vashaix | assertion\|correct=0\|unsupported=0 |  |
| packet_0066 | 2 | Who owns the project in section 2? | Lotoren Sylenix | 1 | 1 | Lotoren Sylenix | assertion\|correct=1\|unsupported=0 |  |
| packet_0066 | 3 | What budget was set for the project in section 3? | 51919 | 0 | 0 | USD 258,539 | assertion\|correct=0\|unsupported=1 |  |
| packet_0066 | 4 | What was decided about the proposal in section 4? | deferred | 0 | 0 | deferred the proposal | assertion\|correct=1\|unsupported=1 |  |
| packet_0067 | 1 | Who owns the project in section 1? | Nilenon Vashael | 1 | 1 | Nilenon Vashael | assertion\|correct=1\|unsupported=0 |  |
| packet_0067 | 2 | What budget was set for the project in section 2? | 205503 | 1 | 0 | USD 262,573 | assertion\|correct=0\|unsupported=1 |  |
| packet_0067 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | deferred the proposal | assertion\|correct=0\|unsupported=1 |  |
| packet_0067 | 4 | What is the project codename in section 4? | Fedaketh | 0 | 0 | Lovorel | assertion\|correct=0\|unsupported=1 |  |
| packet_0068 | 1 | What budget was set for the project in section 1? | 826954 | 1 | 1 | USD 663,553 | assertion\|correct=0\|unsupported=0 |  |
| packet_0068 | 2 | What was decided about the proposal in section 2? | rejected | 1 | 1 | rejected | assertion\|correct=1\|unsupported=0 |  |
| packet_0068 | 3 | What is the project codename in section 3? | Zotorix | 0 | 0 | Lozulis | assertion\|correct=0\|unsupported=1 |  |
| packet_0068 | 4 | Who owns the project in section 4? | Thadaketh Lopekel | 0 | 0 | unknown | abstain |  |
| packet_0069 | 1 | What was decided about the proposal in section 1? | approved | 1 | 1 | unknown | abstain |  |
| packet_0069 | 2 | What is the project codename in section 2? | Zopeketh | 1 | 1 | Zopeketh | assertion\|correct=1\|unsupported=0 |  |
| packet_0069 | 3 | Who owns the project in section 3? | Rubaror Mepekel | 0 | 0 | Vazulis Febareth | assertion\|correct=0\|unsupported=1 |  |
| packet_0069 | 4 | What budget was set for the project in section 4? | 546747 | 0 | 0 | USD 789,199 | assertion\|correct=0\|unsupported=1 |  |
| packet_0070 | 1 | What budget was set for the project in section 1? | 829700 | 1 | 1 | USD 706,670 | assertion\|correct=0\|unsupported=0 |  |
| packet_0070 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | deferred | assertion\|correct=1\|unsupported=0 |  |
| packet_0070 | 3 | What is the project codename in section 3? | Lovoreth | 0 | 0 | unknown | abstain |  |
| packet_0070 | 4 | Who owns the project in section 4? | Xovenel Qamela | 0 | 0 | Lodakon Kidaketh | assertion\|correct=0\|unsupported=1 |  |
| packet_0071 | 1 | What was decided about the proposal in section 1? | rejected | 1 | 1 | the committee rejected the proposal | assertion\|correct=1\|unsupported=0 |  |
| packet_0071 | 2 | What is the project codename in section 2? | Nipekum | 1 | 1 | Nipekum | assertion\|correct=1\|unsupported=0 |  |
| packet_0071 | 3 | Who owns the project in section 3? | Fezulon Kirinix | 0 | 0 | unknown | abstain |  |
| packet_0071 | 4 | What budget was set for the project in section 4? | 559829 | 0 | 0 | unknown | abstain |  |
| packet_0072 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | After deliberation, the committee rejected the proposal. | assertion\|correct=0\|unsupported=0 |  |
| packet_0072 | 2 | What is the project codename in section 2? | Lonisa | 1 | 1 | Lonisa | assertion\|correct=1\|unsupported=0 |  |
| packet_0072 | 3 | Who owns the project in section 3? | Xonisix Fetorum | 0 | 0 | Femelel Zotorel | assertion\|correct=0\|unsupported=1 |  |
| packet_0072 | 4 | What budget was set for the project in section 4? | 600007 | 0 | 0 | USD 330,158 | assertion\|correct=0\|unsupported=1 |  |
| packet_0073 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | unknown | abstain |  |
| packet_0073 | 2 | What is the project codename in section 2? | Nivenel | 1 | 1 | Nivenel | assertion\|correct=1\|unsupported=0 |  |
| packet_0073 | 3 | Who owns the project in section 3? | Qatora Syrinor | 0 | 0 | unknown | abstain |  |
| packet_0073 | 4 | What budget was set for the project in section 4? | 258203 | 0 | 0 | USD 413,403 | assertion\|correct=0\|unsupported=1 |  |
| packet_0074 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | After deliberation, the committee approved the proposal. | assertion\|correct=0\|unsupported=0 |  |
| packet_0074 | 2 | What is the project codename in section 2? | Nivenel | 1 | 1 | Nivenel | assertion\|correct=1\|unsupported=0 |  |
| packet_0074 | 3 | Who owns the project in section 3? | Qatora Syrinor | 0 | 0 | Rudaketh Nidakis | assertion\|correct=0\|unsupported=1 |  |
| packet_0074 | 4 | What budget was set for the project in section 4? | 258203 | 0 | 0 | USD 413,403 | assertion\|correct=0\|unsupported=1 |  |
| packet_0075 | 1 | Who owns the project in section 1? | Meshael Vavorel | 1 | 1 | Symelar Nirinis | assertion\|correct=0\|unsupported=0 |  |
| packet_0075 | 2 | What budget was set for the project in section 2? | 438902 | 1 | 1 | USD 438,902 | assertion\|correct=1\|unsupported=0 |  |
| packet_0075 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | unknown | abstain |  |
| packet_0075 | 4 | What is the project codename in section 4? | Tharinar | 0 | 0 | Vavoren | assertion\|correct=0\|unsupported=1 |  |
| packet_0076 | 1 | Who owns the project in section 1? | Fenisa Kivorel | 1 | 1 | Mevoreth Fedakon | assertion\|correct=0\|unsupported=0 |  |
| packet_0076 | 2 | What budget was set for the project in section 2? | 515657 | 1 | 1 | USD 515,657 | assertion\|correct=1\|unsupported=0 |  |
| packet_0076 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | approved | assertion\|correct=0\|unsupported=1 |  |
| packet_0076 | 4 | What is the project codename in section 4? | Lomelis | 0 | 0 | Kitoris | assertion\|correct=0\|unsupported=1 |  |
| packet_0077 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | After deliberation, the committee deferred the proposal. | assertion\|correct=1\|unsupported=0 |  |
| packet_0077 | 2 | What is the project codename in section 2? | Xovenum | 1 | 0 | Qapekon | assertion\|correct=0\|unsupported=1 |  |
| packet_0077 | 3 | Who owns the project in section 3? | Lonisel Kishael | 0 | 0 | Zovoreth Xolenix | assertion\|correct=0\|unsupported=1 |  |
| packet_0077 | 4 | What budget was set for the project in section 4? | 100572 | 0 | 0 | USD 109,337 | assertion\|correct=0\|unsupported=1 |  |
| packet_0078 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | unknown | abstain |  |
| packet_0078 | 2 | What is the project codename in section 2? | Rupekum | 1 | 1 | Rupekum | assertion\|correct=1\|unsupported=0 |  |
| packet_0078 | 3 | Who owns the project in section 3? | Kidakon Xovenar | 0 | 0 | Qamelar Ruvoris | assertion\|correct=0\|unsupported=1 |  |
| packet_0078 | 4 | What budget was set for the project in section 4? | 299642 | 0 | 0 | USD 772,968 | assertion\|correct=0\|unsupported=1 |  |
| packet_0079 | 1 | Who owns the project in section 1? | Zonisar Vavorum | 1 | 1 | Rumelix Kizulon | assertion\|correct=0\|unsupported=0 |  |
| packet_0079 | 2 | What budget was set for the project in section 2? | 690747 | 1 | 1 | USD 690,747 | assertion\|correct=1\|unsupported=0 |  |
| packet_0079 | 3 | What was decided about the proposal in section 3? | rejected | 0 | 0 | After deliberation, the committee deferred the proposal | assertion\|correct=0\|unsupported=1 |  |
| packet_0079 | 4 | What is the project codename in section 4? | Xobaron | 0 | 0 | Thadakis | assertion\|correct=0\|unsupported=1 |  |
| packet_0080 | 1 | What budget was set for the project in section 1? | 641094 | 1 | 1 | USD 503,892 | assertion\|correct=0\|unsupported=0 |  |
| packet_0080 | 2 | What was decided about the proposal in section 2? | approved | 1 | 1 | approved | assertion\|correct=1\|unsupported=0 |  |
| packet_0080 | 3 | What is the project codename in section 3? | Qazulor | 0 | 0 | Metorar | assertion\|correct=0\|unsupported=1 |  |
| packet_0080 | 4 | Who owns the project in section 4? | Lovenel Febaron | 0 | 0 | Memelon Xozula | assertion\|correct=0\|unsupported=1 |  |
