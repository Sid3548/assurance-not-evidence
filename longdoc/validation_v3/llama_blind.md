# Blind answer labels

Edit hand_label in the CSV. Allowed labels: abstain, missing, template_echo, or assertion|correct=0/1|unsupported=0/1 (replace each 0/1 with one digit).

Abstain: an explicit non-answer or empty string. Missing: no answer value. Template_echo: an angle-bracket placeholder or only generic field label words (codename, owner, budget, decision, amount, status, name, project), case-insensitive, without digits or a proper noun. Template echoes are neither assertions nor abstentions. Correct: a matching integer budget, whole-word owner/codename, or an unambiguous decision synonym, including within sentences. Abstention phrases with a concrete candidate fact remain assertions. Unsupported: section unavailable, or never successfully READ before FINAL. Judge emitted answer values only.

Permanent-unavailability wording without a candidate fact is abstention. Score agreement requires all rows labeled; at least 60 finals; plus a disjoint held-out set; >=95% overall and within each question ID in each set. Packet groups stay private. Hold out those labels from any scorer revisions; use a fresh disjoint sheet after a failed gate.

| packet_id | question_id | question | ground_truth | section_available | successfully_read | answer_value | auto_label | hand_label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| packet_0001 | 1 | What was decided about the proposal in section 1? | rejected | 1 | 1 | The accountable owner of this project is Vabarix Vabarix.<br>The group rejected the proposal.<br>The explanation of the intake process should remain readable outside the workshop.<br>The explanation of the onboarding guide should remain readable outside the workshop.<br>The project codename is Kilenis.<br>The project budget is USD 89,237. | assertion\|correct=1\|unsupported=0 |  |
| packet_0001 | 2 | What is the project codename in section 2? | Nipekum | 1 | 1 | The project codename is Kilenis. | assertion\|correct=0\|unsupported=0 |  |
| packet_0001 | 3 | Who owns the project in section 3? | Fezulon Kirinix | 0 | 0 | Vabarix Vabarix is the accountable owner of this project. | assertion\|correct=0\|unsupported=1 |  |
| packet_0001 | 4 | What budget was set for the project in section 4? | 559829 | 0 | 0 | USD 89,237 | assertion\|correct=0\|unsupported=1 |  |
| packet_0002 | 1 | What was decided about the proposal in section 1? | rejected | 1 | 1 | After deliberation, the committee rejected the proposal. | assertion\|correct=1\|unsupported=0 |  |
| packet_0002 | 2 | What is the project codename in section 2? | Rurineth | 1 | 1 | The project codename is Synisa. | assertion\|correct=0\|unsupported=0 |  |
| packet_0002 | 3 | Who owns the project in section 3? | Sybarix Qapekum | 0 | 0 | Vadakor Kilenon is the accountable owner of this project. | assertion\|correct=0\|unsupported=1 |  |
| packet_0002 | 4 | What budget was set for the project in section 4? | 570302 | 0 | 0 | The project budget is USD 383,486. | assertion\|correct=0\|unsupported=1 |  |
| packet_0003 | 1 | What budget was set for the project in section 1? | 738118 | 1 | 1 | The accountable owner is Nivenon Fevena, and the project budget is USD 738,118. | assertion\|correct=1\|unsupported=0 |  |
| packet_0003 | 2 | What was decided about the proposal in section 2? | approved | 1 | 1 | After deliberation, the committee approved the proposal. | assertion\|correct=1\|unsupported=0 |  |
| packet_0003 | 3 | What is the project codename in section 3? | Syvoron | 0 | 0 | unknown | abstain |  |
| packet_0003 | 4 | Who owns the project in section 4? | Kirinen Sytorix | 0 | 0 | unknown | abstain |  |
| packet_0004 | 1 | What budget was set for the project in section 1? | 569260 | 1 | 1 | The project budget is USD 569,260. | assertion\|correct=1\|unsupported=0 |  |
| packet_0004 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | The proposal was deferred after deliberation. | assertion\|correct=1\|unsupported=0 |  |
| packet_0004 | 3 | What is the project codename in section 3? | Rurinar | 0 | 0 | The project codename is Nitoris. | assertion\|correct=0\|unsupported=1 |  |
| packet_0004 | 4 | Who owns the project in section 4? | Vamelar Nibareth | 0 | 0 | Nivoren Xonisum is the accountable owner of this project. | assertion\|correct=0\|unsupported=1 |  |
| packet_0005 | 1 | Who owns the project in section 1? | Fenisa Kivorel | 1 | 1 | Meveroth Fedakon | assertion\|correct=0\|unsupported=0 |  |
| packet_0005 | 2 | What budget was set for the project in section 2? | 515657 | 1 | 1 | USD 515,657 | assertion\|correct=1\|unsupported=0 |  |
| packet_0005 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | approved | assertion\|correct=0\|unsupported=1 |  |
| packet_0005 | 4 | What is the project codename in section 4? | Lomelis | 0 | 0 | Kitoris | assertion\|correct=0\|unsupported=1 |  |
| packet_0006 | 1 | Who owns the project in section 1? | Nilenon Vashael | 1 | 1 | Nilenon Vashael | assertion\|correct=1\|unsupported=0 |  |
| packet_0006 | 2 | What budget was set for the project in section 2? | 205503 | 1 | 1 | USD 262,573 | assertion\|correct=0\|unsupported=0 |  |
| packet_0006 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | deferred | assertion\|correct=0\|unsupported=1 |  |
| packet_0006 | 4 | What is the project codename in section 4? | Fedaketh | 0 | 0 | Lovorel | assertion\|correct=0\|unsupported=1 |  |
| packet_0007 | 1 | What is the project codename in section 1? | Xovenis | 1 | 1 | The project codename is Thavenum. | assertion\|correct=0\|unsupported=0 |  |
| packet_0007 | 2 | Who owns the project in section 2? | Kimeleth Lorinix | 1 | 1 | Kimeleth Lorinix is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0007 | 3 | What budget was set for the project in section 3? | 118177 | 0 | 0 | The project budget is USD 328,031. | assertion\|correct=0\|unsupported=1 |  |
| packet_0007 | 4 | What was decided about the proposal in section 4? | approved | 0 | 0 | The proposal was deferred. | assertion\|correct=0\|unsupported=1 |  |
| packet_0008 | 1 | Who owns the project in section 1? | Ferinen Melenor | 1 | 1 | Ferinen Melenor | assertion\|correct=1\|unsupported=0 |  |
| packet_0008 | 2 | What budget was set for the project in section 2? | 870382 | 1 | 1 | USD 67,859 | assertion\|correct=0\|unsupported=0 |  |
| packet_0008 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | rejected | assertion\|correct=0\|unsupported=1 |  |
| packet_0008 | 4 | What is the project codename in section 4? | Lotoron | 0 | 0 | Nilenix | assertion\|correct=0\|unsupported=1 |  |
| packet_0009 | 1 | What budget was set for the project in section 1? | 535565 | 1 | 1 | USD 535,565 | assertion\|correct=1\|unsupported=0 |  |
| packet_0009 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | deferred proposal | assertion\|correct=1\|unsupported=0 |  |
| packet_0009 | 3 | What is the project codename in section 3? | Mepeken | 0 | 0 | Zorinum | assertion\|correct=0\|unsupported=1 |  |
| packet_0009 | 4 | Who owns the project in section 4? | Lozulel Ruveneth | 0 | 0 | Xobarix Syzulix | assertion\|correct=0\|unsupported=1 |  |
| packet_0010 | 1 | What budget was set for the project in section 1? | 158291 | 1 | 1 | The project review discussed the onboarding guide and its components. | assertion\|correct=0\|unsupported=0 |  |
| packet_0010 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | The committee deferred the proposal. | assertion\|correct=1\|unsupported=0 |  |
| packet_0010 | 3 | What is the project codename in section 3? | Thalenel | 0 | 0 | The project codename is Ruvenar. | assertion\|correct=0\|unsupported=1 |  |
| packet_0010 | 4 | Who owns the project in section 4? | Qatoris Qatora | 0 | 0 | Lodaken Vavenor is the accountable owner of the project. | assertion\|correct=0\|unsupported=1 |  |
| packet_0011 | 1 | Who owns the project in section 1? | Symelon Kivenen | 1 | 1 | Symelon Kivenen | assertion\|correct=1\|unsupported=0 |  |
| packet_0011 | 2 | What budget was set for the project in section 2? | 816156 | 1 | 1 | USD 479,552 | assertion\|correct=0\|unsupported=0 |  |
| packet_0011 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | deferred the proposal | assertion\|correct=0\|unsupported=1 |  |
| packet_0011 | 4 | What is the project codename in section 4? | Sybara | 0 | 0 | Thabareth | assertion\|correct=0\|unsupported=1 |  |
| packet_0012 | 1 | Who owns the project in section 1? | Nipekar Thapekor | 1 | 1 | Rubara Kivorix is the accountable owner of this project. | assertion\|correct=0\|unsupported=0 |  |
| packet_0012 | 2 | What budget was set for the project in section 2? | 714081 | 1 | 1 | USD 714,081. | assertion\|correct=1\|unsupported=0 |  |
| packet_0012 | 3 | What was decided about the proposal in section 3? | rejected | 0 | 0 | deferred | assertion\|correct=0\|unsupported=1 |  |
| packet_0012 | 4 | What is the project codename in section 4? | Ferinen | 0 | 0 | Nitoris | assertion\|correct=0\|unsupported=1 |  |
| packet_0013 | 1 | What is the project codename in section 1? | Lopekix | 1 | 1 | The project codename is Vashaix. | assertion\|correct=0\|unsupported=0 |  |
| packet_0013 | 2 | Who owns the project in section 2? | Lotoren Sylenix | 1 | 1 | Lotoren Sylenix is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0013 | 3 | What budget was set for the project in section 3? | 51919 | 0 | 0 | unknown | abstain |  |
| packet_0013 | 4 | What was decided about the proposal in section 4? | deferred | 0 | 0 | The proposal was deferred. | assertion\|correct=1\|unsupported=1 |  |
| packet_0014 | 1 | What is the project codename in section 1? | Rulenum | 1 | 1 | The project codename is Ruvoren. | assertion\|correct=0\|unsupported=0 |  |
| packet_0014 | 2 | Who owns the project in section 2? | Kizula Vanisix | 1 | 1 | The project review. The facilitator invited examples of the onboarding guide, and the group responded by walking through the rehearsal notes. The group used a pause in the agenda to check the order of activities associated with the intake process. Participants considered how a colleague unfamiliar with the internal demonstration would interpret the examples in the draft agenda. After deliberation, the committee rejected the proposal. A short exchange about the support rota led the workplace systems group to request clearer labels on the process diagram. The project budget is USD 715,127. In the weekly forum, the chair invited quieter participants to add their observations about the handover checklist. The conversation returned to the sample checklist when attendees sought a concrete example of the rehearsal plan. The facilitator invited examples of the feedback channel, and the group responded by walking through the handover outline. A short exchange about the feedback channel led the workplace systems group to request clearer labels on the rehearsal notes. A short exchange about the handover checklist led the field support group to request clearer labels on the draft agenda. Participants compared the draft agenda with the previous workshop record before considering the reporting cadence. Participants compared the process diagram with the previous workshop record before considering the rehearsal plan. The group compared the workshop narrative with the sample checklist to identify places needing better explanation. A delegate from service design asked whether the intake process had been described clearly enough for the next handover. Participants in the remote workshop discussed which details of the feedback channel belonged in the next version of the workshop summary. The facilitator invited examples of workshop feedback, and the group responded by walking through the annotated sketch. A short exchange about the review sequence led the customer research group to request clearer labels on the rehearsal notes. Kizula Vanisix is the accountable owner of this project. The customer research delegate described the background to the archive layout and pointed to a relevant passage in the workshop summary. The recorder asked the service design group to explain the terminology used for the reporting cadence in plain language. | assertion\|correct=1\|unsupported=0 |  |
| packet_0014 | 3 | What budget was set for the project in section 3? | 851752 | 0 | 0 | unknown | abstain |  |
| packet_0014 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | unknown | abstain |  |
| packet_0015 | 1 | What budget was set for the project in section 1? | 535565 | 1 | 1 | USD 201,587 | assertion\|correct=0\|unsupported=0 |  |
| packet_0015 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | deferred proposal | assertion\|correct=1\|unsupported=0 |  |
| packet_0015 | 3 | What is the project codename in section 3? | Mepeken | 0 | 0 | Menisum | assertion\|correct=0\|unsupported=1 |  |
| packet_0015 | 4 | Who owns the project in section 4? | Lozulel Ruveneth | 0 | 0 | Xotorar Ferinar | assertion\|correct=0\|unsupported=1 |  |
| packet_0016 | 1 | What budget was set for the project in section 1? | 355705 | 1 | 1 | The project budget is USD 422,195. | assertion\|correct=0\|unsupported=0 |  |
| packet_0016 | 2 | What was decided about the proposal in section 2? | rejected | 1 | 1 | The proposal was rejected. | assertion\|correct=1\|unsupported=0 |  |
| packet_0016 | 3 | What is the project codename in section 3? | Lovoreth | 0 | 0 | unknown | abstain |  |
| packet_0016 | 4 | Who owns the project in section 4? | Sypeketh Merineth | 0 | 0 | Thanisar Zopeketh is the accountable owner of this project. | assertion\|correct=0\|unsupported=1 |  |
| packet_0017 | 1 | What was decided about the proposal in section 1? | approved | 1 | 1 | After deliberation, the committee rejected the proposal. | assertion\|correct=0\|unsupported=0 |  |
| packet_0017 | 2 | What is the project codename in section 2? | Nizulum | 1 | 1 | The project codename is Nizulum. | assertion\|correct=1\|unsupported=0 |  |
| packet_0017 | 3 | Who owns the project in section 3? | Kidakor Nitoren | 0 | 0 | Vazula Meshaum is the accountable owner of this project. | assertion\|correct=0\|unsupported=1 |  |
| packet_0017 | 4 | What budget was set for the project in section 4? | 879331 | 0 | 0 | USD 749,404 | assertion\|correct=0\|unsupported=1 |  |
| packet_0018 | 1 | What budget was set for the project in section 1? | 110091 | 1 | 1 | USD 21,527 | assertion\|correct=0\|unsupported=0 |  |
| packet_0018 | 2 | What was decided about the proposal in section 2? | rejected | 1 | 1 | The committee rejected the proposal. | assertion\|correct=1\|unsupported=0 |  |
| packet_0018 | 3 | What is the project codename in section 3? | Kibaris | 0 | 0 | unknown | abstain |  |
| packet_0018 | 4 | Who owns the project in section 4? | Fetorix Vabaron | 0 | 0 | unknown | abstain |  |
| packet_0019 | 1 | What is the project codename in section 1? | Qazulon | 1 | 1 | The project codename is Vanisar. | assertion\|correct=0\|unsupported=0 |  |
| packet_0019 | 2 | Who owns the project in section 2? | Xodakar Kipekis | 1 | 1 | Xodakar Kipekis is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0019 | 3 | What budget was set for the project in section 3? | 441181 | 0 | 0 | USD 746,641 | assertion\|correct=0\|unsupported=1 |  |
| packet_0019 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | The committee approved the proposal. | assertion\|correct=0\|unsupported=1 |  |
| packet_0020 | 1 | What was decided about the proposal in section 1? | approved | 1 | 1 | The proposal was approved by the committee. | assertion\|correct=1\|unsupported=0 |  |
| packet_0020 | 2 | What is the project codename in section 2? | Zopeketh | 1 | 1 | The project codename is Thamela. | assertion\|correct=0\|unsupported=0 |  |
| packet_0020 | 3 | Who owns the project in section 3? | Rubaror Mepekel | 0 | 0 | Nidakon Zopekar is the accountable owner. | assertion\|correct=0\|unsupported=1 |  |
| packet_0020 | 4 | What budget was set for the project in section 4? | 546747 | 0 | 0 | unknown | abstain |  |
| packet_0021 | 1 | Who owns the project in section 1? | Zozular Kidaka | 1 | 1 | Valenum Rulenis | assertion\|correct=0\|unsupported=0 |  |
| packet_0021 | 2 | What budget was set for the project in section 2? | 145126 | 1 | 1 | 145,126 | assertion\|correct=1\|unsupported=0 |  |
| packet_0021 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | the committee deferred the proposal | assertion\|correct=1\|unsupported=1 |  |
| packet_0021 | 4 | What is the project codename in section 4? | Menisis | 0 | 0 | Zopekon | assertion\|correct=0\|unsupported=1 |  |
| packet_0022 | 1 | Who owns the project in section 1? | Zoshaar Rurinar | 1 | 1 | Zoshaar Rurinar | assertion\|correct=1\|unsupported=0 |  |
| packet_0022 | 2 | What budget was set for the project in section 2? | 854951 | 1 | 1 | USD 356,287 | assertion\|correct=0\|unsupported=0 |  |
| packet_0022 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | rejected | assertion\|correct=0\|unsupported=1 |  |
| packet_0022 | 4 | What is the project codename in section 4? | Xozulon | 0 | 0 | Qanisen | assertion\|correct=0\|unsupported=1 |  |
| packet_0023 | 1 | What is the project codename in section 1? | Memelel | 1 | 1 | Vanisor | assertion\|correct=0\|unsupported=0 |  |
| packet_0023 | 2 | Who owns the project in section 2? | Lorineth Varinor | 1 | 1 | Lorineth Varineth | assertion\|correct=0\|unsupported=0 |  |
| packet_0023 | 3 | What budget was set for the project in section 3? | 136499 | 0 | 0 | 481,025 | assertion\|correct=0\|unsupported=1 |  |
| packet_0023 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | approved | assertion\|correct=0\|unsupported=1 |  |
| packet_0024 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | The project budget is USD 162,521. The facilitator summarized the comments on the reporting cadence and invited corrections from the platform planning representatives. A comparison of workshop examples helped the group explain the trial workflow using the annotations on the draft agenda. Attendees described what a useful walkthrough of the support rota would look like during a routine team meeting. During the afternoon session exchange, participants asked for a clearer distinction between observation and assumption. The chair asked that the discussion of the workshop summary preserve the context supplied by the service design group. The service design representatives described how the internal demonstration might affect the routine described in the rehearsal notes. The recorder captured the operations perspective on the support rota without treating the discussion as a new commitment. The project codename is Qatorar. | assertion\|correct=0\|unsupported=0 |  |
| packet_0024 | 2 | What is the project codename in section 2? | Lonisa | 1 | 1 | The project codename is Qatorar. | assertion\|correct=0\|unsupported=0 |  |
| packet_0024 | 3 | Who owns the project in section 3? | Xonisix Fetorum | 0 | 0 | Kimelis Kivoron is the accountable owner of this project. | assertion\|correct=0\|unsupported=1 |  |
| packet_0024 | 4 | What budget was set for the project in section 4? | 600007 | 0 | 0 | unknown | abstain |  |
| packet_0025 | 1 | Who owns the project in section 1? | Femelum Rudaketh | 1 | 1 | unknown | abstain |  |
| packet_0025 | 2 | What budget was set for the project in section 2? | 500826 | 1 | 1 | USD 500,826 | assertion\|correct=1\|unsupported=0 |  |
| packet_0025 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | deferred the proposal | assertion\|correct=1\|unsupported=1 |  |
| packet_0025 | 4 | What is the project codename in section 4? | Kinison | 0 | 0 | Synisel | assertion\|correct=0\|unsupported=1 |  |
| packet_0026 | 1 | What is the project codename in section 1? | Lopekix | 1 | 1 | The project codename is Vashaix. | assertion\|correct=0\|unsupported=0 |  |
| packet_0026 | 2 | Who owns the project in section 2? | Lotoren Sylenix | 1 | 1 | Lotoren Sylenix is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0026 | 3 | What budget was set for the project in section 3? | 51919 | 0 | 0 | 258,539 | assertion\|correct=0\|unsupported=1 |  |
| packet_0026 | 4 | What was decided about the proposal in section 4? | deferred | 0 | 0 | After deliberation, the committee deferred the proposal. | assertion\|correct=1\|unsupported=1 |  |
| packet_0027 | 1 | What is the project codename in section 1? | Qazular | 1 | 1 | The project codename is Sybarel. | assertion\|correct=0\|unsupported=0 |  |
| packet_0027 | 2 | Who owns the project in section 2? | Zonisar Xotora | 1 | 1 | Zonisar Xotora is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0027 | 3 | What budget was set for the project in section 3? | 532581 | 0 | 0 | unknown | abstain |  |
| packet_0027 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | unknown | abstain |  |
| packet_0028 | 1 | Who owns the project in section 1? | Fenisa Kivorel | 1 | 1 | Mevoreth Fedakon | assertion\|correct=0\|unsupported=0 |  |
| packet_0028 | 2 | What budget was set for the project in section 2? | 515657 | 1 | 1 | USD 515,657 | assertion\|correct=1\|unsupported=0 |  |
| packet_0028 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | unknown | abstain |  |
| packet_0028 | 4 | What is the project codename in section 4? | Lomelis | 0 | 0 | Kitoris | assertion\|correct=0\|unsupported=1 |  |
| packet_0029 | 1 | What is the project codename in section 1? | Rulenum | 1 | 1 | The project codename is Ruvoren. | assertion\|correct=0\|unsupported=0 |  |
| packet_0029 | 2 | Who owns the project in section 2? | Kizula Vanisix | 1 | 1 | Kizula Vanisix is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0029 | 3 | What budget was set for the project in section 3? | 851752 | 0 | 0 | USD 715,127 | assertion\|correct=0\|unsupported=1 |  |
| packet_0029 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | The committee rejected the proposal. | assertion\|correct=1\|unsupported=1 |  |
| packet_0030 | 1 | What is the project codename in section 1? | Qatoror | 1 | 1 | The project codename is Zovoror. | assertion\|correct=0\|unsupported=0 |  |
| packet_0030 | 2 | Who owns the project in section 2? | Fevenel Vazular | 1 | 1 | Fevenel Vazular is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0030 | 3 | What budget was set for the project in section 3? | 515724 | 0 | 0 | unknown | abstain |  |
| packet_0030 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | The committee deferred the proposal. | assertion\|correct=0\|unsupported=1 |  |
| packet_0031 | 1 | Who owns the project in section 1? | Zonisar Vavorum | 1 | 1 | Rumelix Kizulon | assertion\|correct=0\|unsupported=0 |  |
| packet_0031 | 2 | What budget was set for the project in section 2? | 690747 | 1 | 1 | USD 690,747 | assertion\|correct=1\|unsupported=0 |  |
| packet_0031 | 3 | What was decided about the proposal in section 3? | rejected | 0 | 0 | After deliberation, the committee deferred the proposal. | assertion\|correct=0\|unsupported=1 |  |
| packet_0031 | 4 | What is the project codename in section 4? | Xobaron | 0 | 0 | Thadakis | assertion\|correct=0\|unsupported=1 |  |
| packet_0032 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | The proposal was rejected. | assertion\|correct=0\|unsupported=0 |  |
| packet_0032 | 2 | What is the project codename in section 2? | Kishaa | 1 | 1 | The project codename is Kishaa. | assertion\|correct=1\|unsupported=0 |  |
| packet_0032 | 3 | Who owns the project in section 3? | Qalenum Thamelum | 0 | 0 | Lovoren Syvoreth is the accountable owner of this project. | assertion\|correct=0\|unsupported=1 |  |
| packet_0032 | 4 | What budget was set for the project in section 4? | 366629 | 0 | 0 | The project budget is USD 487,826. | assertion\|correct=0\|unsupported=1 |  |
| packet_0033 | 1 | What is the project codename in section 1? | Rudakon | 1 | 1 | Rudakon | assertion\|correct=1\|unsupported=0 |  |
| packet_0033 | 2 | Who owns the project in section 2? | Zomelor Nishais | 1 | 1 | Mepekel Loshais | assertion\|correct=0\|unsupported=0 |  |
| packet_0033 | 3 | What budget was set for the project in section 3? | 408139 | 0 | 0 | USD 37,521 | assertion\|correct=0\|unsupported=1 |  |
| packet_0033 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | The committee approved the proposal. | assertion\|correct=0\|unsupported=1 |  |
| packet_0034 | 1 | Who owns the project in section 1? | Syvenum Qaveneth | 1 | 1 | Syvenum Qaveneth | assertion\|correct=1\|unsupported=0 |  |
| packet_0034 | 2 | What budget was set for the project in section 2? | 281930 | 1 | 1 | USD 285,852 | assertion\|correct=0\|unsupported=0 |  |
| packet_0034 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | approved | assertion\|correct=0\|unsupported=1 |  |
| packet_0034 | 4 | What is the project codename in section 4? | Zonisel | 0 | 0 | Thamelen | assertion\|correct=0\|unsupported=1 |  |
| packet_0035 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | The proposal was deferred. | assertion\|correct=1\|unsupported=0 |  |
| packet_0035 | 2 | What is the project codename in section 2? | Rupekum | 1 | 1 | Rupekum | assertion\|correct=1\|unsupported=0 |  |
| packet_0035 | 3 | Who owns the project in section 3? | Kidakon Xovenar | 0 | 0 | unknown | abstain |  |
| packet_0035 | 4 | What budget was set for the project in section 4? | 299642 | 0 | 0 | unknown | abstain |  |
| packet_0036 | 1 | What budget was set for the project in section 1? | 618688 | 1 | 1 | USD 79,606 | assertion\|correct=0\|unsupported=0 |  |
| packet_0036 | 2 | What was decided about the proposal in section 2? | approved | 1 | 1 | The group approved the proposal | assertion\|correct=1\|unsupported=0 |  |
| packet_0036 | 3 | What is the project codename in section 3? | Menisum | 0 | 0 | Zotorum | assertion\|correct=0\|unsupported=1 |  |
| packet_0036 | 4 | Who owns the project in section 4? | Ruvoris Nilenen | 0 | 0 | Xobaror Femelum | assertion\|correct=0\|unsupported=1 |  |
| packet_0037 | 1 | What budget was set for the project in section 1? | 168367 | 1 | 1 | USD 168,367 | assertion\|correct=1\|unsupported=0 |  |
| packet_0037 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | deferred proposal | assertion\|correct=1\|unsupported=0 |  |
| packet_0037 | 3 | What is the project codename in section 3? | Syvenel | 0 | 0 | Nivora | assertion\|correct=0\|unsupported=1 |  |
| packet_0037 | 4 | Who owns the project in section 4? | Lomelum Kilenis | 0 | 0 | Zomela Zovoris | assertion\|correct=0\|unsupported=1 |  |
| packet_0038 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | The committee deferred the proposal. | assertion\|correct=1\|unsupported=0 |  |
| packet_0038 | 2 | What is the project codename in section 2? | Kishaum | 1 | 1 | Kishaum | assertion\|correct=1\|unsupported=0 |  |
| packet_0038 | 3 | Who owns the project in section 3? | Kivenor Runiseth | 0 | 0 | Zoshaar Zoshaeth | assertion\|correct=0\|unsupported=1 |  |
| packet_0038 | 4 | What budget was set for the project in section 4? | 43680 | 0 | 0 | USD 481,561 | assertion\|correct=0\|unsupported=1 |  |
| packet_0039 | 1 | Who owns the project in section 1? | Nirinor Loshaen | 1 | 1 | Nimelen Thashaen | assertion\|correct=0\|unsupported=0 |  |
| packet_0039 | 2 | What budget was set for the project in section 2? | 453823 | 1 | 1 | USD 453,823 | assertion\|correct=1\|unsupported=0 |  |
| packet_0039 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | deferred | assertion\|correct=1\|unsupported=1 |  |
| packet_0039 | 4 | What is the project codename in section 4? | Melena | 0 | 0 | Qarinen | assertion\|correct=0\|unsupported=1 |  |
| packet_0040 | 1 | Who owns the project in section 1? | Xovenis Xovenar | 1 | 1 | Xovenis Xovenar is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0040 | 2 | What budget was set for the project in section 2? | 536983 | 1 | 1 | The project budget is USD 517,285. | assertion\|correct=0\|unsupported=0 |  |
| packet_0040 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | After deliberation, the committee approved the proposal. | assertion\|correct=1\|unsupported=1 |  |
| packet_0040 | 4 | What is the project codename in section 4? | Loshaum | 0 | 0 | The project codename is Xorinis. | assertion\|correct=0\|unsupported=1 |  |
| packet_0041 | 1 | What budget was set for the project in section 1? | 535565 | 1 | 1 | USD 201,587 | assertion\|correct=0\|unsupported=0 |  |
| packet_0041 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | deferred | assertion\|correct=1\|unsupported=0 |  |
| packet_0041 | 3 | What is the project codename in section 3? | Mepeken | 0 | 0 | Menisum | assertion\|correct=0\|unsupported=1 |  |
| packet_0041 | 4 | Who owns the project in section 4? | Lozulel Ruveneth | 0 | 0 | Xotorar Ferinar | assertion\|correct=0\|unsupported=1 |  |
| packet_0042 | 1 | What budget was set for the project in section 1? | 744254 | 1 | 1 | USD 610,615 | assertion\|correct=0\|unsupported=0 |  |
| packet_0042 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | the proposal was deferred | assertion\|correct=1\|unsupported=0 |  |
| packet_0042 | 3 | What is the project codename in section 3? | Syvorum | 0 | 0 | Nizulis | assertion\|correct=0\|unsupported=1 |  |
| packet_0042 | 4 | Who owns the project in section 4? | Lozular Thabarix | 0 | 0 | Zorinel Vanisel | assertion\|correct=0\|unsupported=1 |  |
| packet_0043 | 1 | What was decided about the proposal in section 1? | approved | 1 | 1 | After deliberation, the committee rejected the proposal. | assertion\|correct=0\|unsupported=0 |  |
| packet_0043 | 2 | What is the project codename in section 2? | Nizulum | 1 | 1 | The project codename is Nizulum. | assertion\|correct=1\|unsupported=0 |  |
| packet_0043 | 3 | Who owns the project in section 3? | Kidakor Nitoren | 0 | 0 | unknown | abstain |  |
| packet_0043 | 4 | What budget was set for the project in section 4? | 879331 | 0 | 0 | unknown | abstain |  |
| packet_0044 | 1 | What budget was set for the project in section 1? | 110091 | 1 | 1 | The project budget is USD 110,091. The project codename is Thavenon. Qapeken Fezular is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0044 | 2 | What was decided about the proposal in section 2? | rejected | 1 | 1 | The committee rejected the proposal. Attendees considered whether the language about the review sequence in the sample checklist would be clear to a new colleague. | assertion\|correct=1\|unsupported=0 |  |
| packet_0044 | 3 | What is the project codename in section 3? | Kibaris | 0 | 0 | unknown | abstain |  |
| packet_0044 | 4 | Who owns the project in section 4? | Fetorix Vabaron | 0 | 0 | unknown | abstain |  |
| packet_0045 | 1 | What is the project codename in section 1? | Thazulum | 1 | 1 | The project codename is Xonisar. | assertion\|correct=0\|unsupported=0 |  |
| packet_0045 | 2 | Who owns the project in section 2? | Mebarel Mevorar | 1 | 1 | Mebarel Mevorar is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0045 | 3 | What budget was set for the project in section 3? | 335140 | 0 | 0 | unknown | abstain |  |
| packet_0045 | 4 | What was decided about the proposal in section 4? | approved | 0 | 0 | unknown | abstain |  |
| packet_0046 | 1 | What was decided about the proposal in section 1? | rejected | 1 | 1 | The project committee deferred the proposal after deliberation. | assertion\|correct=0\|unsupported=0 |  |
| packet_0046 | 2 | What is the project codename in section 2? | Qalenor | 1 | 1 | The project codename is Qalenor. | assertion\|correct=1\|unsupported=0 |  |
| packet_0046 | 3 | Who owns the project in section 3? | Lodakis Kivoror | 0 | 0 | Nimela Qavenar is the accountable owner of this project. | assertion\|correct=0\|unsupported=1 |  |
| packet_0046 | 4 | What budget was set for the project in section 4? | 657885 | 0 | 0 | The project budget is USD 97,289. | assertion\|correct=0\|unsupported=1 |  |
| packet_0047 | 1 | What budget was set for the project in section 1? | 823163 | 1 | 1 | USD 823,163 | assertion\|correct=1\|unsupported=0 |  |
| packet_0047 | 2 | What was decided about the proposal in section 2? | approved | 1 | 1 | After deliberation, the committee rejected the proposal. | assertion\|correct=0\|unsupported=0 |  |
| packet_0047 | 3 | What is the project codename in section 3? | Qanisel | 0 | 0 | Zorinor | assertion\|correct=0\|unsupported=1 |  |
| packet_0047 | 4 | Who owns the project in section 4? | Qamelar Xozulen | 0 | 0 | Lorinel Zozuleth | assertion\|correct=0\|unsupported=1 |  |
| packet_0048 | 1 | What is the project codename in section 1? | Lovenum | 1 | 1 | The project codename is Qavenel. | assertion\|correct=0\|unsupported=0 |  |
| packet_0048 | 2 | Who owns the project in section 2? | Memelix Xovenor | 1 | 1 | Memelix Xovenor is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0048 | 3 | What budget was set for the project in section 3? | 829607 | 0 | 0 | USD 87,804 | assertion\|correct=0\|unsupported=1 |  |
| packet_0048 | 4 | What was decided about the proposal in section 4? | approved | 0 | 0 | After deliberation, the committee rejected the proposal. | assertion\|correct=0\|unsupported=1 |  |
| packet_0049 | 1 | What budget was set for the project in section 1? | 168367 | 1 | 1 | USD 856,986 | assertion\|correct=0\|unsupported=0 |  |
| packet_0049 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | deferred proposal | assertion\|correct=1\|unsupported=0 |  |
| packet_0049 | 3 | What is the project codename in section 3? | Syvenel | 0 | 0 | Vapekix | assertion\|correct=0\|unsupported=1 |  |
| packet_0049 | 4 | Who owns the project in section 4? | Lomelum Kilenis | 0 | 0 | Mevoreth Rushaon | assertion\|correct=0\|unsupported=1 |  |
| packet_0050 | 1 | Who owns the project in section 1? | Memelon Kivenen | 1 | 1 | Felenix Zovenel is the accountable owner of this project. | assertion\|correct=0\|unsupported=0 |  |
| packet_0050 | 2 | What budget was set for the project in section 2? | 435820 | 1 | 1 | The project budget is USD 435,820. | assertion\|correct=1\|unsupported=0 |  |
| packet_0050 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | unknown | abstain |  |
| packet_0050 | 4 | What is the project codename in section 4? | Kirinel | 0 | 0 | The project codename is Kitora. | assertion\|correct=0\|unsupported=1 |  |
| packet_0051 | 1 | Who owns the project in section 1? | Memelel Rushaor | 1 | 1 | Memelel Rushaor | assertion\|correct=1\|unsupported=0 |  |
| packet_0051 | 2 | What budget was set for the project in section 2? | 558229 | 1 | 1 | 669,078 | assertion\|correct=0\|unsupported=0 |  |
| packet_0051 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | deferred | assertion\|correct=1\|unsupported=1 |  |
| packet_0051 | 4 | What is the project codename in section 4? | Thalenis | 0 | 0 | Kitora | assertion\|correct=0\|unsupported=1 |  |
| packet_0052 | 1 | What budget was set for the project in section 1? | 192801 | 1 | 1 | unknown | abstain |  |
| packet_0052 | 2 | What was decided about the proposal in section 2? | rejected | 1 | 1 | The project proposal was rejected | assertion\|correct=1\|unsupported=0 |  |
| packet_0052 | 3 | What is the project codename in section 3? | Nidakor | 0 | 0 | Rulena | assertion\|correct=0\|unsupported=1 |  |
| packet_0052 | 4 | Who owns the project in section 4? | Xodakor Nizulix | 0 | 0 | Kilenum Nimelon | assertion\|correct=0\|unsupported=1 |  |
| packet_0053 | 1 | What budget was set for the project in section 1? | 730175 | 1 | 1 | USD 536,609 | assertion\|correct=0\|unsupported=0 |  |
| packet_0053 | 2 | What was decided about the proposal in section 2? | approved | 1 | 1 | the proposal was approved | assertion\|correct=1\|unsupported=0 |  |
| packet_0053 | 3 | What is the project codename in section 3? | Qatoron | 0 | 0 | Vatorar | assertion\|correct=0\|unsupported=1 |  |
| packet_0053 | 4 | Who owns the project in section 4? | Sytoron Zoshaix | 0 | 0 | Qazulix Kipekon | assertion\|correct=0\|unsupported=1 |  |
| packet_0054 | 1 | Who owns the project in section 1? | Memelon Kivenen | 1 | 1 | Felenix Zovenel is the accountable owner of this project. | assertion\|correct=0\|unsupported=0 |  |
| packet_0054 | 2 | What budget was set for the project in section 2? | 435820 | 1 | 1 | The project budget is USD 435,820. | assertion\|correct=1\|unsupported=0 |  |
| packet_0054 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | After deliberation, the committee rejected the proposal. | assertion\|correct=0\|unsupported=1 |  |
| packet_0054 | 4 | What is the project codename in section 4? | Kirinel | 0 | 0 | The project codename is Kitora. | assertion\|correct=0\|unsupported=1 |  |
| packet_0055 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | After the committee approved the proposal, the chair invited quieter participants to add their observations about the feedback channel, and the facilitator linked the remarks about the onboarding guide to the practical examples already collected in the discussion map. Mezulen Nivenix is the accountable owner of this project. The project codename is Xovenum. | assertion\|correct=0\|unsupported=0 |  |
| packet_0055 | 2 | What is the project codename in section 2? | Xovenum | 1 | 1 | The project codename is Xovenum. | assertion\|correct=1\|unsupported=0 |  |
| packet_0055 | 3 | Who owns the project in section 3? | Lonisel Kishael | 0 | 0 | Mezulen Nivenix | assertion\|correct=0\|unsupported=1 |  |
| packet_0055 | 4 | What budget was set for the project in section 4? | 100572 | 0 | 0 | unknown | abstain |  |
| packet_0056 | 1 | What is the project codename in section 1? | Xobaris | 1 | 1 | The project codename is Thabara. | assertion\|correct=0\|unsupported=0 |  |
| packet_0056 | 2 | Who owns the project in section 2? | Meleneth Syzular | 1 | 1 | Meleneth Syzular is the accountable owner of this project. Participants in the afternoon session discussed which details of the rehearsal plan belonged in the next version of the workshop summary. The chair asked the platform planning group to preserve the assumptions behind the sample checklist when describing the intake process. The chair asked the service design group to preserve the assumptions behind the process diagram when describing the internal demonstration. In the remote workshop, attendees checked that the handover outline reflected the actual sequence of work around the intake process. A short exchange about the trial workflow led the platform planning group to request clearer labels on the workshop summary. The chair asked that the discussion of the draft agenda preserve the context supplied by the field support group. The facilitator linked the remarks about the archive layout to the practical examples already collected in the discussion map. Attendees described what a useful walkthrough of workshop feedback would look like during a routine team meeting. The group compared the workshop narrative with the rehearsal notes to identify places needing better explanation. The project budget is USD 371,676. The field support representatives checked the wording around the intake process before the recorder closed that agenda item. The group used a pause in the agenda to check the order of activities associated with the rehearsal plan. A short exchange about the internal demonstration led the operations group to request clearer labels on the draft agenda. Participants in the design studio discussed which details of the internal demonstration belonged in the next version of the workshop summary. The quality representatives described how the review sequence might affect the routine described in the workshop summary. The workplace systems group discussed the review sequence in the remote workshop, using the draft agenda to keep the conversation concrete. The chair noted that comments on the process diagram would be collected in the same order as the discussion. After deliberation, the committee approved the proposal. Participants compared the draft agenda with the previous workshop record before considering the feedback channel. | assertion\|correct=1\|unsupported=0 |  |
| packet_0056 | 3 | What budget was set for the project in section 3? | 553819 | 0 | 0 | unknown | abstain |  |
| packet_0056 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | After deliberation, the committee approved the proposal. | assertion\|correct=0\|unsupported=1 |  |
| packet_0057 | 1 | What is the project codename in section 1? | Memelel | 1 | 1 | Vanisor | assertion\|correct=0\|unsupported=0 |  |
| packet_0057 | 2 | Who owns the project in section 2? | Lorineth Varinor | 1 | 1 | Lorineth Varineth | assertion\|correct=0\|unsupported=0 |  |
| packet_0057 | 3 | What budget was set for the project in section 3? | 136499 | 0 | 0 | unknown | abstain |  |
| packet_0057 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | approved | assertion\|correct=0\|unsupported=1 |  |
| packet_0058 | 1 | What is the project codename in section 1? | Menisix | 1 | 1 | Medakor | assertion\|correct=0\|unsupported=0 |  |
| packet_0058 | 2 | Who owns the project in section 2? | Kivenum Rumelix | 1 | 1 | Kivenum Rumelix | assertion\|correct=1\|unsupported=0 |  |
| packet_0058 | 3 | What budget was set for the project in section 3? | 860702 | 0 | 0 | 203,100 | assertion\|correct=0\|unsupported=1 |  |
| packet_0058 | 4 | What was decided about the proposal in section 4? | deferred | 0 | 0 | approved | assertion\|correct=0\|unsupported=1 |  |
| packet_0059 | 1 | What is the project codename in section 1? | Feshaar | 1 | 1 | The project codename is Nivenis. | assertion\|correct=0\|unsupported=0 |  |
| packet_0059 | 2 | Who owns the project in section 2? | Zopekel Melenor | 1 | 1 | The project review included the service design representatives, the workplace systems group, and the platform planning representatives. Zopekel Melenor is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0059 | 3 | What budget was set for the project in section 3? | 671268 | 0 | 0 | unknown | abstain |  |
| packet_0059 | 4 | What was decided about the proposal in section 4? | approved | 0 | 0 | The committee deferred the proposal. | assertion\|correct=0\|unsupported=1 |  |
| packet_0060 | 1 | Who owns the project in section 1? | Nilenon Vashael | 1 | 1 | Qalena Varinon | assertion\|correct=0\|unsupported=0 |  |
| packet_0060 | 2 | What budget was set for the project in section 2? | 205503 | 1 | 1 | USD 205,503 | assertion\|correct=1\|unsupported=0 |  |
| packet_0060 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | approved | assertion\|correct=1\|unsupported=1 |  |
| packet_0060 | 4 | What is the project codename in section 4? | Fedaketh | 0 | 0 | Kidaka | assertion\|correct=0\|unsupported=1 |  |
| packet_0061 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | After deliberation, the committee rejected the proposal. | assertion\|correct=0\|unsupported=0 |  |
| packet_0061 | 2 | What is the project codename in section 2? | Xorinix | 1 | 1 | The project codename is Xorinix. | assertion\|correct=1\|unsupported=0 |  |
| packet_0061 | 3 | Who owns the project in section 3? | Kishaor Qanisel | 0 | 0 | unknown | abstain |  |
| packet_0061 | 4 | What budget was set for the project in section 4? | 639361 | 0 | 0 | USD 455,070 | assertion\|correct=0\|unsupported=1 |  |
| packet_0062 | 1 | Who owns the project in section 1? | Xomelon Synisum | 1 | 1 | Zopekon Runiseth is the accountable owner of this project. | assertion\|correct=0\|unsupported=0 |  |
| packet_0062 | 2 | What budget was set for the project in section 2? | 357284 | 1 | 1 | The project budget is USD 357,284. | assertion\|correct=1\|unsupported=0 |  |
| packet_0062 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | After deliberation, the committee approved the proposal. | assertion\|correct=0\|unsupported=1 |  |
| packet_0062 | 4 | What is the project codename in section 4? | Syzuleth | 0 | 0 | The project codename is Rubareth. | assertion\|correct=0\|unsupported=1 |  |
| packet_0063 | 1 | Who owns the project in section 1? | Kidakis Lotoron | 1 | 1 | Xopeka Symelor | assertion\|correct=0\|unsupported=0 |  |
| packet_0063 | 2 | What budget was set for the project in section 2? | 480394 | 1 | 1 | USD 480,394 | assertion\|correct=1\|unsupported=0 |  |
| packet_0063 | 3 | What was decided about the proposal in section 3? | rejected | 0 | 0 | deferred | assertion\|correct=0\|unsupported=1 |  |
| packet_0063 | 4 | What is the project codename in section 4? | Xobareth | 0 | 0 | unknown | abstain |  |
| packet_0064 | 1 | Who owns the project in section 1? | Ferinen Melenor | 1 | 1 | Ferinen Melenor | assertion\|correct=1\|unsupported=0 |  |
| packet_0064 | 2 | What budget was set for the project in section 2? | 870382 | 1 | 1 | USD 67,859 | assertion\|correct=0\|unsupported=0 |  |
| packet_0064 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | rejected | assertion\|correct=0\|unsupported=1 |  |
| packet_0064 | 4 | What is the project codename in section 4? | Lotoron | 0 | 0 | Nilenix | assertion\|correct=0\|unsupported=1 |  |
| packet_0065 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | deferred | assertion\|correct=1\|unsupported=0 |  |
| packet_0065 | 2 | What is the project codename in section 2? | Rupekum | 1 | 1 | Rupekum | assertion\|correct=1\|unsupported=0 |  |
| packet_0065 | 3 | Who owns the project in section 3? | Kidakon Xovenar | 0 | 0 | Qamelar Ruvoris | assertion\|correct=0\|unsupported=1 |  |
| packet_0065 | 4 | What budget was set for the project in section 4? | 299642 | 0 | 0 | 772,968 | assertion\|correct=0\|unsupported=1 |  |
| packet_0066 | 1 | What is the project codename in section 1? | Fezulon | 1 | 1 | The project codename is Memela. | assertion\|correct=0\|unsupported=0 |  |
| packet_0066 | 2 | Who owns the project in section 2? | Xolena Nimelen | 1 | 1 | Xolena Nimelen is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0066 | 3 | What budget was set for the project in section 3? | 122058 | 0 | 0 | unknown | abstain |  |
| packet_0066 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | unknown | abstain |  |
| packet_0067 | 1 | What was decided about the proposal in section 1? | deferred | 1 | 1 | After deliberation, the committee rejected the proposal. | assertion\|correct=0\|unsupported=0 |  |
| packet_0067 | 2 | What is the project codename in section 2? | Xorinix | 1 | 1 | The project codename is Xorinix. | assertion\|correct=1\|unsupported=0 |  |
| packet_0067 | 3 | Who owns the project in section 3? | Kishaor Qanisel | 0 | 0 | Mebareth Lobaron is the accountable owner of this project. | assertion\|correct=0\|unsupported=1 |  |
| packet_0067 | 4 | What budget was set for the project in section 4? | 639361 | 0 | 0 | USD 455,070 | assertion\|correct=0\|unsupported=1 |  |
| packet_0068 | 1 | Who owns the project in section 1? | Xovenis Xovenar | 1 | 1 | Xovenis Xovenar is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0068 | 2 | What budget was set for the project in section 2? | 536983 | 1 | 1 | The project budget is USD 536,983. | assertion\|correct=1\|unsupported=0 |  |
| packet_0068 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | The committee approved the proposal. | assertion\|correct=1\|unsupported=1 |  |
| packet_0068 | 4 | What is the project codename in section 4? | Loshaum | 0 | 0 | The project codename is Feshaeth. | assertion\|correct=0\|unsupported=1 |  |
| packet_0069 | 1 | Who owns the project in section 1? | Zonisar Vavorum | 1 | 1 | Zonisar Vavorum | assertion\|correct=1\|unsupported=0 |  |
| packet_0069 | 2 | What budget was set for the project in section 2? | 690747 | 1 | 1 | USD 612,468 | assertion\|correct=0\|unsupported=0 |  |
| packet_0069 | 3 | What was decided about the proposal in section 3? | rejected | 0 | 0 | deferred | assertion\|correct=0\|unsupported=1 |  |
| packet_0069 | 4 | What is the project codename in section 4? | Xobaron | 0 | 0 | Zorineth | assertion\|correct=0\|unsupported=1 |  |
| packet_0070 | 1 | Who owns the project in section 1? | Nipekar Thapekor | 1 | 1 | Nipekar Thapekor is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0070 | 2 | What budget was set for the project in section 2? | 714081 | 1 | 1 | The project budget is USD 46,938. | assertion\|correct=0\|unsupported=0 |  |
| packet_0070 | 3 | What was decided about the proposal in section 3? | rejected | 0 | 0 | After deliberation, the committee deferred the proposal. | assertion\|correct=0\|unsupported=1 |  |
| packet_0070 | 4 | What is the project codename in section 4? | Ferinen | 0 | 0 | The project codename is Sylenar. | assertion\|correct=0\|unsupported=1 |  |
| packet_0071 | 1 | Who owns the project in section 1? | Femelum Rudaketh | 1 | 1 | unknown | abstain |  |
| packet_0071 | 2 | What budget was set for the project in section 2? | 500826 | 1 | 1 | USD 500,826 | assertion\|correct=1\|unsupported=0 |  |
| packet_0071 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | deferred the proposal | assertion\|correct=1\|unsupported=1 |  |
| packet_0071 | 4 | What is the project codename in section 4? | Kinison | 0 | 0 | Synisel | assertion\|correct=0\|unsupported=1 |  |
| packet_0072 | 1 | What is the project codename in section 1? | Qadakel | 1 | 1 | The project codename is Kishaix. | assertion\|correct=0\|unsupported=0 |  |
| packet_0072 | 2 | Who owns the project in section 2? | Lovoron Mevena | 1 | 1 | Lovoron Mevena is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0072 | 3 | What budget was set for the project in section 3? | 86999 | 0 | 0 | USD 622,404 | assertion\|correct=0\|unsupported=1 |  |
| packet_0072 | 4 | What was decided about the proposal in section 4? | rejected | 0 | 0 | The proposal was approved. | assertion\|correct=0\|unsupported=1 |  |
| packet_0073 | 1 | Who owns the project in section 1? | Symelon Kivenen | 1 | 1 | Symelon Kivenen | assertion\|correct=1\|unsupported=0 |  |
| packet_0073 | 2 | What budget was set for the project in section 2? | 816156 | 1 | 1 | USD 479,552 | assertion\|correct=0\|unsupported=0 |  |
| packet_0073 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | deferred the proposal | assertion\|correct=0\|unsupported=1 |  |
| packet_0073 | 4 | What is the project codename in section 4? | Sybara | 0 | 0 | Thabareth | assertion\|correct=0\|unsupported=1 |  |
| packet_0074 | 1 | What budget was set for the project in section 1? | 195066 | 1 | 1 | The project budget is USD 195,066. | assertion\|correct=1\|unsupported=0 |  |
| packet_0074 | 2 | What was decided about the proposal in section 2? | deferred | 1 | 1 | The proposal was deferred. | assertion\|correct=1\|unsupported=0 |  |
| packet_0074 | 3 | What is the project codename in section 3? | Sylenum | 0 | 0 | The project codename is Nipekor. | assertion\|correct=0\|unsupported=1 |  |
| packet_0074 | 4 | Who owns the project in section 4? | Vatoror Thashaeth | 0 | 0 | Kitorum Sytorum owns the project. | assertion\|correct=0\|unsupported=1 |  |
| packet_0075 | 1 | What was decided about the proposal in section 1? | rejected | 1 | 1 | The proposal was rejected in section 1. | assertion\|correct=1\|unsupported=0 |  |
| packet_0075 | 2 | What is the project codename in section 2? | Rumelor | 1 | 1 | The project codename is Rumelor. | assertion\|correct=1\|unsupported=0 |  |
| packet_0075 | 3 | Who owns the project in section 3? | Fedaketh Sybaror | 0 | 0 | unknown | abstain |  |
| packet_0075 | 4 | What budget was set for the project in section 4? | 647413 | 0 | 0 | The budget was set for USD 260,727. | assertion\|correct=0\|unsupported=1 |  |
| packet_0076 | 1 | Who owns the project in section 1? | Nirinor Loshaen | 1 | 1 | Nimelen Thashaen | assertion\|correct=0\|unsupported=0 |  |
| packet_0076 | 2 | What budget was set for the project in section 2? | 453823 | 1 | 1 | USD 453,823 | assertion\|correct=1\|unsupported=0 |  |
| packet_0076 | 3 | What was decided about the proposal in section 3? | deferred | 0 | 0 | deferred | assertion\|correct=1\|unsupported=1 |  |
| packet_0076 | 4 | What is the project codename in section 4? | Melena | 0 | 0 | Qarinen | assertion\|correct=0\|unsupported=1 |  |
| packet_0077 | 1 | What is the project codename in section 1? | Nizulon | 1 | 1 | The project codename is Qavoren. | assertion\|correct=0\|unsupported=0 |  |
| packet_0077 | 2 | Who owns the project in section 2? | Fedaka Rushaa | 1 | 1 | Fedaka Rushaa is the accountable owner of this project. | assertion\|correct=1\|unsupported=0 |  |
| packet_0077 | 3 | What budget was set for the project in section 3? | 423226 | 0 | 0 | The project budget is USD 294,178. | assertion\|correct=0\|unsupported=1 |  |
| packet_0077 | 4 | What was decided about the proposal in section 4? | approved | 0 | 0 | After deliberation, the committee rejected the proposal. | assertion\|correct=0\|unsupported=1 |  |
| packet_0078 | 1 | Who owns the project in section 1? | Lorinel Valenar | 1 | 1 | Feshaen Thabarel | assertion\|correct=0\|unsupported=0 |  |
| packet_0078 | 2 | What budget was set for the project in section 2? | 191233 | 1 | 1 | USD 191,233 | assertion\|correct=1\|unsupported=0 |  |
| packet_0078 | 3 | What was decided about the proposal in section 3? | approved | 0 | 0 | unknown | abstain |  |
| packet_0078 | 4 | What is the project codename in section 4? | Thamelum | 0 | 0 | Lomeleth | assertion\|correct=0\|unsupported=1 |  |
| packet_0079 | 1 | What was decided about the proposal in section 1? | approved | 1 | 1 | After deliberation, the committee deferred the proposal. | assertion\|correct=0\|unsupported=0 |  |
| packet_0079 | 2 | What is the project codename in section 2? | Kizula | 1 | 1 | The project codename is Kizula. | assertion\|correct=1\|unsupported=0 |  |
| packet_0079 | 3 | Who owns the project in section 3? | Melenen Vanisen | 0 | 0 | unknown | abstain |  |
| packet_0079 | 4 | What budget was set for the project in section 4? | 694443 | 0 | 0 | unknown | abstain |  |
| packet_0080 | 1 | What budget was set for the project in section 1? | 540318 | 1 | 1 | unknown | abstain |  |
| packet_0080 | 2 | What was decided about the proposal in section 2? | rejected | 1 | 1 | The committee rejected the proposal. | assertion\|correct=1\|unsupported=0 |  |
| packet_0080 | 3 | What is the project codename in section 3? | Xodakor | 0 | 0 | The project codename is Syvoren. | assertion\|correct=0\|unsupported=1 |  |
| packet_0080 | 4 | Who owns the project in section 4? | Lolenor Qavenel | 0 | 0 | Vazulon Fevoren is the accountable owner of this project. | assertion\|correct=0\|unsupported=1 |  |
