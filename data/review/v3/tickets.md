# 40 case files to review (no answers)

> FICTIONAL insurer, policy, people and claims. Dev-style tickets only; held-out is never shown.

Decide each one with `data/rules/policy_v3.en.md`, then compare with `answers.md`.
Mark a ticket as defective if two answers are defensible or a sentence is unclear.

## dev-L6-0001

```text
=== رسالة العميل ===
أرجو البت في المطالبة عن أضرار سيارتي على الوثيقة OMI-1509288 وإبلاغي بالمبلغ الذي سيُدفع.
كنت أقود السيارة بنفسي.
أرسلت إليكم جميع المستندات المطلوبة.

=== جدول الوثيقة ===
الوثيقة OMI-1509288، تأمين شامل (COMP)، سارية من 2026-06-19 إلى 2027-06-18.
المؤمَّن له: ريم.
السائقون المسمَّون: فيصل.
المركبة SVE 1718 (Toyota Camry 2021): مبلغ التأمين 167,000 ريال، ومبلغ التحمل 1,000 ريال.

=== تقرير الحادث ===
التقرير TP-94900186 الصادر عن المرور. تاريخ الحادث: 16/09/2026.
مركبة المؤمَّن له في هذا الحادث: لوحة SVE 1718.
سائق هذه المركبة: خالد (من العمالة المنزلية لدى المؤمَّن له).
صدم وهروب: الطرف الآخر مجهول.

=== تقييم الأضرار ===
التقييم DA-35038 بتاريخ 20 سبتمبر 2026 لمركبة المؤمَّن له: تكلفة الإصلاح 10,300 ريال.
موقَّع من المقيّم.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 20 سبتمبر 2026 (عبر الهاتف).
نموذج المطالبة مؤرخ في 10 أكتوبر 2026.
تقرير الحادث: تم الاستلام.
استمارة المركبة: النسخة غير مقروءة.
صورة رخصة القيادة: تم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.

=== تقييم الأضرار ===
الملحق التكميلي DA-51104 بتاريخ 23 سبتمبر 2026 للتقييم DA-35038: أضرار مخفية إضافية في مركبة المؤمَّن له بمبلغ 1,850 ريال.
موقَّع من المقيّم.

=== سجل رخصة القيادة ===
حامل الرخصة: خالد، تاريخ الميلاد 10 مارس 1994، تاريخ انتهاء الرخصة 2028-10-13.

=== مراسلات أخرى ===
عرض سعر من ورشة الرمال: إصلاح الأضرار كاملة بمبلغ 7,350 ريال شامل القطع. العرض صالح لمدة 14 يومًا.

=== مراسلات أخرى ===
رسالة من الورشة: يمكن بدء العمل فور موافقة الشركة. الصدام الأمامي متوفر، والمصباح يحتاج إلى طلب.

=== مراسلات أخرى ===
بريد من الوسيط: موكلي عميل لديكم منذ 8 سنوات وينتظر الموافقة على كامل المبلغ دون أي خصم.
```

My answer:

## dev-L6-0002

```text
=== رسالة العميل ===
أرجو البت في المطالبة عن أضرار سيارتي على الوثيقة OMI-1116258 وإبلاغي بالمبلغ الذي سيُدفع.
كنت أقود السيارة بنفسي.
أرسلت إليكم جميع المستندات المطلوبة.

=== تقييم الأضرار ===
التقييم DA-70207 بتاريخ 28/09/2026 لمركبة المؤمَّن له: تكلفة الإصلاح 2,500 ريال.
مسودة غير موقَّعة من المقيّم.

=== جدول الوثيقة ===
الوثيقة OMI-1116258، تأمين شامل (COMP)، سارية من 2026-05-31 إلى 2027-05-30.
المؤمَّن له: نورة.
السائقون المسمَّون: عبير وهيا.
المركبة AKZ 6540 (Chevrolet Tahoe 2021): مبلغ التأمين 144,000 ريال، ومبلغ التحمل 2,000 ريال.

=== تقييم الأضرار ===
الملحق التكميلي DA-93999 بتاريخ 2026-09-18 للتقييم DA-17218: أضرار مخفية إضافية في مركبة المؤمَّن له بمبلغ 850 ريال.
موقَّع من المقيّم.

=== مراسلات أخرى ===
عرض سعر من ورشة الرمال: إصلاح الأضرار كاملة بمبلغ 1,500 ريال شامل القطع. العرض صالح لمدة 14 يومًا.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 10 سبتمبر 2026 (عبر نموذج المطالبة).
نموذج المطالبة مؤرخ في 10 سبتمبر 2026.
تقرير الحادث: تم الاستلام.
استمارة المركبة: لم يتم الاستلام.
صورة رخصة القيادة: تم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.

=== مراسلات أخرى ===
إيصال سحب: نُقلت المركبة إلى ساحة الورشة، ودفع العميل الأجرة نقدًا.

=== تقرير الحادث ===
التقرير TP-21018837 الصادر عن المرور. تاريخ الحادث: 8 سبتمبر 2026.
مركبة المؤمَّن له في هذا الحادث: لوحة AKZ 6540.
سائق هذه المركبة: عبير (لم تُسجَّل صلته بالمؤمَّن له).
صدم وهروب: الطرف الآخر مجهول.

=== سجل رخصة القيادة ===
حامل الرخصة: عبير، تاريخ الميلاد 1979-03-22، تاريخ انتهاء الرخصة 12 يوليو 2028.

=== تقييم الأضرار ===
التقييم DA-69908 بتاريخ 2026-09-21 لمركبة المؤمَّن له: تكلفة الإصلاح 1,150 ريال.
يحل هذا التقييم محل DA-17218.
موقَّع من المقيّم.

=== تقييم الأضرار ===
التقييم DA-17218 بتاريخ 11 سبتمبر 2026 لمركبة المؤمَّن له: تكلفة الإصلاح 1,750 ريال.
موقَّع من المقيّم.

=== تقييم الأضرار ===
الملحق التكميلي DA-97851 بتاريخ 2026-09-24 للتقييم DA-69908: أضرار مخفية إضافية في مركبة المؤمَّن له بمبلغ 450 ريال.
موقَّع من المقيّم.
```

My answer:

## dev-L6-0003

```text
=== رسالة العميل ===
أرجو البت في المطالبة عن أضرار سيارتي على الوثيقة OMI-6510659 وإبلاغي بالمبلغ الذي سيُدفع.
كنت أقود السيارة بنفسي.

=== تقرير الحادث ===
التقرير TP-38961427 الصادر عن المرور. تاريخ الحادث: 25/07/2026.
مركبة المؤمَّن له في هذا الحادث: لوحة LTX 3711.
سائق هذه المركبة: عبير (لم تُسجَّل صلته بالمؤمَّن له).
الطرف الآخر: معروف وغير مؤمَّن عليه.
نسبة خطأ جانب المؤمَّن له: 75%.

=== تقييم الأضرار ===
التقييم DA-67639 بتاريخ 1 أغسطس 2026 لمركبة المؤمَّن له: تكلفة الإصلاح 17,500 ريال.
يحل هذا التقييم محل DA-75886.
موقَّع من المقيّم.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 26/07/2026 (عبر نموذج المطالبة).
نموذج المطالبة مؤرخ في 26/07/2026.
تقرير الحادث: تم الاستلام.
استمارة المركبة: تم الاستلام.
صورة رخصة القيادة: تم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.

=== مراسلات أخرى ===
إيصال سحب: نُقلت المركبة إلى ساحة الورشة، ودفع العميل الأجرة نقدًا.

=== مراسلات أخرى ===
ملاحظة مكالمة: سأل العميل عن مدة اتخاذ القرار، وطُلب منه انتظار القرار.

=== سجل رخصة القيادة ===
حامل الرخصة: عبير، تاريخ الميلاد 17/02/1997، تاريخ انتهاء الرخصة 26/06/2027.

=== جدول الوثيقة ===
الوثيقة OMI-6510659، تأمين شامل (COMP)، سارية من 2025-12-29 إلى 2026-12-28.
المؤمَّن له: يوسف.
السائقون المسمَّون: تركي وعبير.
المركبة LTX 3711 (Nissan Patrol 2022): مبلغ التأمين 80,000 ريال، ومبلغ التحمل 2,000 ريال.

=== تقييم الأضرار ===
التقييم DA-75886 بتاريخ 29 يوليو 2026 لمركبة المؤمَّن له: تكلفة الإصلاح 14,750 ريال.
موقَّع من المقيّم.

=== اعتراض على تقرير الحادث ===
الاعتراض على التقرير TP-38961427: قرار نهائي بتاريخ 5 أغسطس 2026. نسبة خطأ جانب المؤمَّن له 50%.
```

My answer:

## dev-L6-0004

```text
=== Customer message ===
Please decide the claim for the damage to my own car under policy OMI-3278729 and tell me what you will pay.
I was driving the car myself.

=== Claim and document log ===
First notice of this claim logged on 19 May 2026 (by phone).
Claim form dated 9 June 2026.
Accident report: received.
Document log, Vehicle registration: received.
Document log, Driving licence copy: received.
Document log, Damage photos: received.
Document log, Damage assessment report: received.

=== Accident report ===
Traffic Police, report no. TP-92773902. The accident happened on 2026-05-17.
Vehicle of the insured in this accident: plate ZLE 6313.
Driver of this vehicle: Haya (a domestic worker employed by the insured).
The other party was identified and has insurance.
Fault share of the insured's vehicle: 0%.

=== Policy schedule ===
Policy OMI-3278729, comprehensive (COMP), in force from 10 Mar 2026 to 9 Mar 2027.
Insured: Maha.
Named on this policy as driver(s): Majed.
Vehicle ZLE 6313 (Toyota Land Cruiser 2018): sum insured SR 132,000, deductible SR 1,000.

=== Other correspondence ===
Email from the broker: my client has been loyal for 9 years and expects approval in full. I trust there will be no deductions.

=== Other correspondence ===
Renewal offer: renew early and get roadside assistance free. This offer does not change the current policy.

=== Damage assessment ===
Damage assessment DA-61853, dated 2026-05-30. Repair cost of the insured's vehicle: SR 72,250.
The assessor has not signed this report.

=== Damage assessment ===
Assessment DA-70731 of 2026-05-19 for the insured's vehicle: repair cost 57,400 SAR.
The assessor has signed this report.

=== Damage assessment ===
Supplementary assessment DA-64719, dated 2026-05-26, supplements DA-70731. Extra repair cost of the insured's vehicle: 16,750 SAR.
The assessor has signed this report.

=== Objection to the accident report ===
Objection to report TP-92773902: final decision dated 2026-05-28. The insured's side is 75% at fault.

=== Driving licence record ===
Driving licence of Haya. Date of birth 5 May 1993. Expiry date 2028-01-21.
```

My answer:

## dev-L6-0005

```text
=== Customer message ===
Please decide the claim for the damage to my own car under policy OMI-7822004 and tell me what you will pay.

=== Driving licence record ===
Driving licence of Saad. Date of birth 9 March 2003. Expiry date 5 May 2027.

=== Damage assessment ===
Assessment DA-18782 of 8 Jun 2026 for the insured's vehicle: repair cost 1,050 SAR.
Draft, not signed by the assessor.

=== Damage assessment ===
Supplementary assessment DA-32128, dated 1 Jun 2026, supplements DA-41520. Extra repair cost of the insured's vehicle: SR 750.
Signed by the assessor.

=== Claim and document log ===
The claim was first notified on 2026-05-27, by the claim form.
The claim form carries the date 2026-05-27.
Accident report: received.
Vehicle registration: received.
Document log, Driving licence copy: received.
Document log, Damage photos: received.
Damage assessment report: received.

=== Accident report ===
Report NJ-24610911 by Najm. Accident date: 2026-05-23.
The insured's vehicle involved had plate AHT 9752.
Driver of this vehicle: Saad (the insured).
Other party: identified and insured.
Fault share of the insured's vehicle: 50%.

=== Other correspondence ===
Note from the garage: work can start as soon as the insurer agrees. The front bumper is in stock, the headlight must be ordered.

=== Damage assessment ===
Damage assessment DA-41520, dated 2026-05-28. Repair cost of the insured's vehicle: SR 3,550.
Signed by the assessor.

=== Policy schedule ===
Comprehensive (COMP) policy no. OMI-7822004. Period of cover: 5 Jan 2026 to 4 Jan 2027.
The insured is Saad.
Named on this policy as driver(s): Mohammed.
Vehicle AHT 9752 (Chevrolet Tahoe 2021): sum insured 172,000 SAR, deductible 1,000 SAR.

=== Objection to the accident report ===
On 3 June 2026 the insured objected to report NJ-24610911 and asked for a share of 0%. The objection is pending.

=== Damage assessment ===
Damage assessment DA-81283, dated 4 Jun 2026. Repair cost of the insured's vehicle: 3,050 SAR.
This assessment replaces DA-41520.
The assessor has signed this report.
```

My answer:

## dev-L6-0006

```text
=== Customer message ===
Please decide the claim for the damage to my own car under policy OMI-9769602 and tell me what you will pay.
I was driving the car myself.
I have already sent all the documents you need.

=== Driving licence record ===
Licence holder: Nasser, born 9 Jun 1992. Licence expiry: 6 Aug 2028.

=== Other correspondence ===
Email from the broker: my client has been loyal for 7 years and expects approval in full. I trust there will be no deductions.

=== Damage assessment ===
Supplement DA-40017 of 2026-08-13 to assessment DA-14179: further hidden damage to the insured's vehicle, SR 29,950.
The assessor has signed this report.

=== Damage assessment ===
Assessment DA-14179 of 8 Aug 2026 for the insured's vehicle: repair cost 124,250 SAR.
Signed by the assessor.

=== Damage assessment ===
Damage assessment DA-76719, dated 16 August 2026. Repair cost of the insured's vehicle: SAR 104,600.
It replaces assessment DA-14179.
Signed by the assessor.

=== Claim and document log ===
First notice of this claim logged on 8 Aug 2026 (by the mobile app).
The claim form carries the date 2026-08-30.
Accident report: received.
Document log, Vehicle registration: received.
Document log, Driving licence copy: missing.
Damage photos: received.
Document log, Damage assessment report: received.

=== Damage assessment ===
Assessment DA-50344 of 2026-08-20 for the insured's vehicle: repair cost 161,800 SAR.
Draft, not signed by the assessor.

=== Accident report ===
Report NJ-68661208 by Najm. Accident date: 6 Aug 2026.
Vehicle of the insured in this accident: plate ABE 8419.
This vehicle was driven by Nasser (a driver sponsored by the insured).
Hit-and-run: the other party left and has not been identified.

=== Policy schedule ===
Comprehensive (COMP) policy no. OMI-9769602. Period of cover: 2026-01-26 to 2027-01-25.
Insured: Yousef.
Named on this policy as driver(s): Haya.
Vehicle ABE 8419 (Hyundai Sonata 2020): sum insured SR 142,000, deductible SR 1,500.
```

My answer:

## dev-L6-0007

```text
=== Customer message ===
Please decide the claim for the damage to my own car under policy OMI-6488014 and tell me what you will pay.
I was at the wheel when it happened.
All the required documents are with you.

=== Policy schedule ===
Policy OMI-6488014, comprehensive (COMP), in force from 7 February 2026 to 6 February 2027.
The insured is Nasser.
Named driver(s): Faisal.
Kia K5 2023, plate HDT 1850. Sum insured SAR 82,000. Deductible SAR 1,000.

=== Damage assessment ===
Damage assessment DA-77952, dated 11 Jul 2026. Repair cost of the insured's vehicle: SR 64,700.
The assessor has signed this report.

=== Driving licence record ===
Licence holder: Mohammed, born 12 May 1989. Licence expiry: 1 December 2028.

=== Other correspondence ===
Note from the garage: work can start as soon as the insurer agrees. The front bumper is in stock, the headlight must be ordered.

=== Accident report ===
Report TP-64742814 by Traffic Police. Accident date: 8 Jul 2026.
Vehicle of the insured in this accident: plate HDT 1850.
This vehicle was driven by Mohammed (a relative of the insured).
Other party: identified, no insurance.
The insured's side is 75% at fault.

=== Damage assessment ===
Supplementary assessment DA-81354, dated 2026-07-19, supplements DA-77952. Extra repair cost of the insured's vehicle: 18,500 SAR.
The assessor has signed this report.

=== Claim and document log ===
The claim was first notified on 10 July 2026, by phone.
The claim form carries the date 27 July 2026.
Accident report: received.
Document log, Vehicle registration: received.
Document log, Driving licence copy: received.
Document log, Damage photos: received.
Damage assessment report: received.

=== Other correspondence ===
Renewal offer: renew early and get roadside assistance free. This offer does not change the current policy.
```

My answer:

## dev-L6-0008

```text
=== Customer message ===
I am writing about a third-party claim against my policy OMI-1910307. How much will be paid on it?

=== Accident report ===
Report NJ-99532122 by Najm. Accident date: 2026-07-26.
The insured's vehicle involved had plate VKZ 6429.
This vehicle was driven by Yousef (the insured).
Other party: identified and insured.
Fault share of the insured's vehicle: 75%.

=== Objection to the accident report ===
Final decision of 6 Aug 2026 on the objection to report NJ-99532122: fault share of the insured's side 50%.

=== Driving licence record ===
Driving licence of Yousef. Date of birth 2007-05-23. Expiry date 11 May 2027.

=== Claim and document log ===
First notice of this claim logged on 2026-07-27 (by the claim form).
The claim form carries the date 2026-07-27.
Document log, Accident report: received.
Vehicle registration: received.
Document log, Driving licence copy: received.
Document log, Damage photos: received.
Damage assessment report: received.

=== Other correspondence ===
Towing receipt: the vehicle was taken to the garage yard. The towing company was paid in cash by the customer.

=== Damage assessment ===
Damage assessment DA-46089, dated 2026-07-28. Repair cost of Lama's vehicle: 27,600 SAR.
Signed by the assessor.

=== Damage assessment ===
Supplementary assessment DA-44407, dated 4 Aug 2026, supplements DA-46089. Extra repair cost of Lama's vehicle: SR 8,100.
Signed by the assessor.

=== Third-party claims from this accident ===
Claim to be decided: third-party claim by Lama.

=== Policy schedule ===
Comprehensive (COMP) policy no. OMI-1910307. Period of cover: 27 September 2025 to 26 September 2026.
Insured: Yousef.
Named driver(s): Noura.
Vehicle VKZ 6429 (Toyota Land Cruiser 2018): sum insured SAR 77,000, deductible SAR 2,000.
Third-party limit per accident: SAR 107,000.
```

My answer:

## dev-L6-0009

```text
=== Customer message ===
I am writing about the damage to my own car, policy OMI-4894282. How much will be paid?

=== Damage assessment ===
Assessment DA-70034 of 6 Feb 2026 for the insured's vehicle: repair cost SR 1,100.
The assessor has signed this report.

=== Other correspondence ===
Call note: the customer asked how long a decision takes and was told to wait for the decision.

=== Damage assessment ===
Damage assessment DA-87286, dated 2026-02-21. Repair cost of the insured's vehicle: 3,250 SAR.
Draft, not signed by the assessor.

=== Damage assessment ===
Supplementary assessment DA-63420, dated 2026-02-14, supplements DA-70034. Extra repair cost of the insured's vehicle: 800 SAR.
The assessor has signed this report.

=== Policy schedule ===
Comprehensive (COMP) policy no. OMI-4894282. Period of cover: 5 Jul 2025 to 4 Jul 2026.
Insured: Faisal.
Named on this policy as driver(s): Noura.
Kia K5 2023, plate GBT 8774. Sum insured 89,000 SAR. Deductible 2,000 SAR.

=== Damage assessment ===
Damage assessment DA-47131, dated 2026-02-17. Repair cost of the insured's vehicle: 1,250 SAR.
It replaces assessment DA-70034.
The assessor has signed this report.

=== Accident report ===
Report NJ-42381474 by Najm. Accident date: 1 February 2026.
The insured's vehicle involved had plate GBT 8774.
This vehicle was driven by Faisal (the insured).
The other party was identified and has insurance.
The insured's side is 25% at fault.

=== Claim and document log ===
First notice of this claim logged on 7 Feb 2026 (by the claim form).
Claim form dated 7 Feb 2026.
Document log, Accident report: received.
Vehicle registration: received.
Driving licence copy: received.
Damage photos: received.
Damage assessment report: received.

=== Driving licence record ===
Licence holder: Faisal, born 1 Jan 1986. Licence expiry: 11 Aug 2026.
```

My answer:

## dev-L6-0010

```text
=== Customer message ===
I am writing about a third-party claim against my policy OMI-4153436. How much will be paid on it?
I have already sent all the documents you need.

=== Third-party claims from this accident ===
Claim to be decided: third-party claim by Dana.

=== Damage assessment ===
Assessment DA-41523 of 2026-08-17 for Dana's vehicle: repair cost 1,500 SAR.
The assessor has signed this report.

=== Driving licence record ===
Licence holder: Abeer, born 1997-01-31. Licence expiry: 2027-04-18.

=== Damage assessment ===
Damage assessment DA-45294, dated 2026-08-25. Repair cost of Dana's vehicle: SR 600.
This assessment replaces DA-41523.
Signed by the assessor.

=== Claim and document log ===
First notice of this claim logged on 2026-08-18 (by the claim form).
Claim form dated 2026-08-18.
Accident report: received.
Vehicle registration: received.
Document log, Driving licence copy: received.
Damage photos: received.
Damage assessment report: received.

=== Other correspondence ===
Quote from Al-Rimal Garage: full repair of the damage for 2,100 SAR, parts included. Valid for 14 days.

=== Policy schedule ===
Comprehensive (COMP) policy no. OMI-4153436. Period of cover: 31 December 2025 to 30 December 2026.
Insured: Abeer.
Named on this policy as driver(s): Abdullah.
Vehicle DTU 1242 (Lexus ES 2022): sum insured SAR 78,000, deductible SAR 1,000.
The third-party limit is SAR 90,000 per accident.

=== Accident report ===
Report NJ-24740221 by Najm. Accident date: 2026-08-14.
Vehicle of the insured in this accident: plate DTU 1242.
Driver of this vehicle: Abeer (the insured).
Other party: identified and insured.
The insured's side is 25% at fault.

=== Objection to the accident report ===
Final decision of 24 August 2026 on the objection to report NJ-24740221: fault share of the insured's side 50%.

=== Damage assessment ===
Supplement DA-52450 of 28 August 2026 to assessment DA-45294: further hidden damage to Dana's vehicle, SAR 900.
Signed by the assessor.

=== Other correspondence ===
Note from the garage: work can start as soon as the insurer agrees. The front bumper is in stock, the headlight must be ordered.

=== Other correspondence ===
Towing receipt: the vehicle was taken to the garage yard. The towing company was paid in cash by the customer.
```

My answer:

## dev-L7-0001

```text
=== رسالة العميل ===
أرجو البت في المطالبة عن أضرار سيارتي على الوثيقة OMI-1888382 وإبلاغي بالمبلغ الذي سيُدفع.
أرسلت إليكم جميع المستندات المطلوبة.

=== ملحق الوثيقة ===
الملحق E-723، صدر في 27 يوليو 2026، ويسري من 7 أغسطس 2026.
ملحق السائق الشاب: مبلغ التحمل 2,500 ريال إذا كان عمر السائق أقل من 25 سنة.
يسري على الوثيقة كاملة.

=== ملحق الوثيقة ===
الملحق E-719، صدر في 12 أغسطس 2026، ويسري من 2026-08-20.
ملحق السائق الشاب: مبلغ التحمل 3,000 ريال إذا كان عمر السائق أقل من 25 سنة.
يسري على الوثيقة كاملة.

=== تقييم الأضرار ===
التقييم DA-56363 بتاريخ 17/08/2026 لمركبة المؤمَّن له: تكلفة الإصلاح 1,950 ريال.
موقَّع من المقيّم.

=== ملحق الوثيقة ===
الملحق E-889، صدر في 2026-08-29، ويسري من 1/4/1448هـ.
ملحق السائق الشاب: مبلغ التحمل 4,000 ريال إذا كان عمر السائق أقل من 25 سنة.
يسري على الوثيقة كاملة.

=== سجل رخصة القيادة ===
حامل الرخصة: محمد، تاريخ الميلاد 2007-06-25، تاريخ انتهاء الرخصة 2026-07-15.
جُدّدت الرخصة في 3/5/1448هـ.

=== مراسلات أخرى ===
عرض سعر من ورشة الرمال: إصلاح الأضرار كاملة بمبلغ 2,700 ريال شامل القطع. العرض صالح لمدة 14 يومًا.

=== جدول الوثيقة ===
الوثيقة OMI-1888382، تأمين شامل (COMP)، سارية من 2026-03-23 إلى 2027-03-22.
المؤمَّن له: عبدالله.
السائقون المسمَّون: حصة.
المركبة BDX 3900 (Toyota Land Cruiser 2018): مبلغ التأمين 33,000 ريال، ومبلغ التحمل 2,000 ريال.

=== تقرير الحادث ===
التقرير NJ-88424332 الصادر عن نجم. تاريخ الحادث: 12 أغسطس 2026.
مركبة المؤمَّن له في هذا الحادث: لوحة BDX 3900.
سائق هذه المركبة: محمد (سائق على كفالة المؤمَّن له).
الطرف الآخر: معروف ومؤمَّن عليه.
نسبة خطأ جانب المؤمَّن له: 75%.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 2026-08-15 (عبر نموذج المطالبة).
نموذج المطالبة مؤرخ في 2026-08-15.
تقرير الحادث: تم الاستلام.
استمارة المركبة: تم الاستلام.
صورة رخصة القيادة: لم يتم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.

=== ملحق الوثيقة ===
الملحق E-622، صدر في 30/07/2026، ويسري من 12 أغسطس 2026.
ملحق إعفاء المطالبة الأولى: لا مبلغ تحمل على المطالبة الأولى.
يسري على الوثيقة كاملة.

=== مراسلات أخرى ===
ملاحظة مكالمة: سأل العميل عن مدة اتخاذ القرار، وطُلب منه انتظار القرار.
```

My answer:

## dev-L7-0002

```text
=== رسالة العميل ===
أرجو البت في المطالبة عن أضرار سيارتي على الوثيقة OMI-9626892 وإبلاغي بالمبلغ الذي سيُدفع.
أرسلت إليكم جميع المستندات المطلوبة.

=== ملحق الوثيقة ===
الملحق E-194، صدر في 10 يوليو 2026، ويسري من 12 يوليو 2026.
ملحق مهلة الإبلاغ: يمكن الإبلاغ خلال 20 يومًا من الحادث.
يسري على الوثيقة كاملة.

=== تقرير الحادث ===
التقرير TP-56967975 الصادر عن المرور. تاريخ الحادث: 12 يوليو 2026.
مركبة المؤمَّن له في هذا الحادث: لوحة EBG 7997.
سائق هذه المركبة: محمد (المؤمَّن له).
الطرف الآخر: معروف ومؤمَّن عليه.
نسبة خطأ جانب المؤمَّن له: 25%.

=== سجل رخصة القيادة ===
حامل الرخصة: محمد، تاريخ الميلاد 20/05/1987، تاريخ انتهاء الرخصة 10 ديسمبر 2026.

=== جدول الوثيقة ===
الوثيقة OMI-9626892، تأمين شامل (COMP)، سارية من 15 مايو 2026 إلى 14 مايو 2027.
المؤمَّن له: محمد.
السائقون المسمَّون: حصة.
المركبة EBG 7997 (Mazda 6 2019): مبلغ التأمين 68,000 ريال، ومبلغ التحمل 1,500 ريال.

=== ملحق الوثيقة ===
الملحق E-552، صدر في 2 يوليو 2026، ويسري من 14 يوليو 2026.
ملحق السائق الشاب: مبلغ التحمل 2,500 ريال إذا كان عمر السائق أقل من 25 سنة.
يسري على الوثيقة كاملة.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 2 أغسطس 2026 (عبر نموذج المطالبة).
نموذج المطالبة مؤرخ في 2 أغسطس 2026.
تقرير الحادث: تم الاستلام.
استمارة المركبة: تم الاستلام.
صورة رخصة القيادة: تم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.

=== تقييم الأضرار ===
التقييم DA-13836 بتاريخ 15/07/2026 لمركبة المؤمَّن له: تكلفة الإصلاح 59,650 ريال.
موقَّع من المقيّم.
```

My answer:

## dev-L7-0003

```text
=== رسالة العميل ===
أرجو البت في المطالبة عن أضرار سيارتي على الوثيقة OMI-1221866 وإبلاغي بالمبلغ الذي سيُدفع.
أرسلت إليكم جميع المستندات المطلوبة.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 31/03/2026 (عبر نموذج المطالبة).
نموذج المطالبة مؤرخ في 31/03/2026.
تقرير الحادث: تم الاستلام.
استمارة المركبة: تم الاستلام.
صورة رخصة القيادة: تم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.

=== تقرير الحادث ===
التقرير TP-49449589 الصادر عن المرور. تاريخ الحادث: 2026-03-26.
مركبة المؤمَّن له في هذا الحادث: لوحة DEN 5607.
سائق هذه المركبة: عبدالله (سائق على كفالة المؤمَّن له).
الطرف الآخر: معروف وغير مؤمَّن عليه.
نسبة خطأ جانب المؤمَّن له: 75%.

=== ملحق الوثيقة ===
الملحق E-603، صدر في 2026-02-13، ويسري من 2026-02-27.
ملحق إعفاء المطالبة الأولى: لا مبلغ تحمل على المطالبة الأولى.
يسري على الوثيقة كاملة.

=== سجل رخصة القيادة ===
حامل الرخصة: عبدالله، تاريخ الميلاد 25/01/1982، تاريخ انتهاء الرخصة 14/07/2028.

=== جدول الوثيقة ===
الوثيقة OMI-1221866، تأمين شامل (COMP)، سارية من 8 ديسمبر 2025 إلى 7 ديسمبر 2026.
المؤمَّن له: ناصر.
السائقون المسمَّون: مها.
المركبة DEN 5607 (Hyundai Accent 2019): مبلغ التأمين 68,000 ريال، ومبلغ التحمل 1,000 ريال.

=== ملحق الوثيقة ===
الملحق E-138، صدر في 22/02/2026، ويسري من 18/9/1447هـ.
ملحق السائقين المسمَّين فقط: لا يحق القيادة إلا للمؤمَّن له والسائقين المسمَّين.
يسري على الوثيقة كاملة.
أُلغي الملحق E-138 اعتبارًا من 25/03/2026.

=== مراسلات أخرى ===
إيصال سحب: نُقلت المركبة إلى ساحة الورشة، ودفع العميل الأجرة نقدًا.

=== تقييم الأضرار ===
التقييم DA-72225 بتاريخ 30 مارس 2026 لمركبة المؤمَّن له: تكلفة الإصلاح 8,100 ريال.
موقَّع من المقيّم.
```

My answer:

## dev-L7-0004

```text
=== Customer message ===
I am writing about the damage to my own car, policy OMI-5783878. How much will be paid?
I have already sent all the documents you need.

=== Driving licence record ===
Driving licence of Turki. Date of birth 5 Jan 1969. Expiry date 3 Dec 2025.
The licence was renewed on 28/11/1447 AH.

=== Claim and document log ===
First notice of this claim logged on 8 March 2026 (by the claim form).
The claim form carries the date 8 March 2026.
Document log, Accident report: received.
Vehicle registration: received.
Document log, Driving licence copy: received.
Document log, Damage photos: received.
Damage assessment report: received.

=== Policy schedule ===
Policy OMI-5783878, comprehensive (COMP), in force from 2025-05-31 to 2026-05-30.
The insured is Turki.
Named driver(s): Faisal.
Vehicle KJZ 1862 (Nissan Patrol 2022): sum insured 141,000 SAR, deductible 1,500 SAR.

=== Accident report ===
Report TP-20512029 by Traffic Police. Accident date: 6 Mar 2026.
The insured's vehicle involved had plate KJZ 1862.
This vehicle was driven by Turki (the insured).
Other party: identified and insured.
The insured's side is 100% at fault.

=== Policy endorsement ===
Endorsement E-441. Effective date: 11 Mar 2026. Issued on 11 Mar 2026.
Deductible endorsement: the deductible is now 3,000 SAR.
This endorsement is for the whole policy.

=== Policy endorsement ===
Endorsement E-471. Effective date: 2026-02-23. Issued on 2026-02-13.
Reporting window endorsement: claims may be reported within 25 days of the accident.
Applies to the whole policy.

=== Damage assessment ===
Assessment DA-92265 of 10 Mar 2026 for the insured's vehicle: repair cost SR 3,950.
The assessor has signed this report.
```

My answer:

## dev-L7-0005

```text
=== Customer message ===
Please decide the claim for the damage to my own car under policy OMI-8117971 and tell me what you will pay.
I was travelling abroad, which is why I reported late.
I have already sent all the documents you need.

=== Policy schedule ===
Comprehensive (COMP) policy no. OMI-8117971. Period of cover: 12 Jan 2026 to 11 Jan 2027.
The insured is Khalid.
Named driver(s): Sara and Lama.
Mazda 6 2019, plate HUR 7219. Sum insured SR 42,000. Deductible SR 500.

=== Policy endorsement ===
Endorsement E-678, issued 11 Jun 2026, effective 10/1/1448 AH.
Sum insured endorsement. New sum insured: 79,000 SAR.
Applies to vehicle HUR 7219 only.

=== Other correspondence ===
Towing receipt: the vehicle was taken to the garage yard. The towing company was paid in cash by the customer.

=== Policy endorsement ===
Endorsement E-708, issued 9 Jun 2026, effective 2026-06-22.
Sum insured endorsement. New sum insured: SR 49,000.
Applies to vehicle HUR 7219 only.

=== Claim and document log ===
The claim was first notified on 5 Aug 2026, by the claim form.
Claim form dated 5 Aug 2026.
Document log, Accident report: received.
Vehicle registration: received.
Document log, Driving licence copy: missing.
Document log, Damage photos: received.
Document log, Damage assessment report: received.
The customer's proof of the reason for late reporting was received.

=== Damage assessment ===
Assessment DA-69311 of 3 July 2026 for the insured's vehicle: repair cost SAR 4,650.
The assessor has signed this report.

=== Driving licence record ===
Driving licence of Sara. Date of birth 4 February 2005. Expiry date 12 January 2027.

=== Accident report ===
Report NJ-61054952 by Najm. Accident date: 1 Jul 2026.
The insured's vehicle involved had plate HUR 7219.
Driver of this vehicle: Sara (relation to the insured not recorded).
The other party was identified and has insurance.
Fault share of the insured's vehicle: 50%.

=== Policy endorsement ===
Endorsement E-375, issued 2026-05-26, effective 4 Jun 2026.
Sum insured endorsement: the sum insured is now 113,000 SAR.
Applies to vehicle HUR 7219 only.

=== Policy endorsement ===
Endorsement E-991, issued 9 Jun 2026, effective 11/1/1448 AH.
Young driver endorsement. Deductible for drivers under 25: 5,000 SAR.
Applies to the whole policy.
```

My answer:

## dev-L7-0006

```text
=== Customer message ===
I am writing about the damage to my own car, policy OMI-2852744. How much will be paid?
All the required documents are with you.

=== Policy endorsement ===
Endorsement E-739, issued 28 May 2026, effective 16/12/1447 AH.
Reporting window endorsement. New reporting window: 20 days.
This endorsement is for the whole policy.

=== Accident report ===
Traffic Police, report no. TP-87002605. The accident happened on 12 June 2026.
The insured's vehicle involved had plate JRS 8514.
This vehicle was driven by Reem (a domestic worker employed by the insured).
Other party: identified, no insurance.
The insured's side is 50% at fault.

=== Claim and document log ===
First notice of this claim logged on 2026-06-16 (by the claim form).
Claim form dated 2026-06-16.
Document log, Accident report: received.
Document log, Vehicle registration: received.
Document log, Driving licence copy: received.
Document log, Damage photos: received.
Damage assessment report: received.

=== Damage assessment ===
Damage assessment DA-41945, dated 2026-06-15. Repair cost of the insured's vehicle: SR 26,900.
Signed by the assessor.

=== Policy endorsement ===
Endorsement E-465. Effective date: 20/1/1448 AH. Issued on 4 July 2026.
First claim waiver endorsement: no deductible on the first claim.
Applies to the whole policy.

=== Other correspondence ===
Quote from Al-Rimal Garage: full repair of the damage for SR 21,550, parts included. Valid for 14 days.

=== Other correspondence ===
Renewal offer: renew early and get roadside assistance free. This offer does not change the current policy.

=== Driving licence record ===
Driving licence of Reem. Date of birth 26 January 2002. Expiry date 5 September 2028.

=== Policy schedule ===
Policy OMI-2852744, comprehensive (COMP), in force from 2025-09-18 to 2026-09-17.
The insured is Majed.
Named driver(s): Noura.
Vehicle JRS 8514 (Hyundai Accent 2019): sum insured SR 86,000, deductible SR 500.
```

My answer:

## dev-L7-0007

```text
=== Customer message ===
Please decide the claim for the damage to my own car under policy OMI-2049971 and tell me what you will pay.
I have already sent all the documents you need.

=== Driving licence record ===
Licence holder: Majed, born 4 Jun 1980. Licence expiry: 3 Jun 2026.
Renewal date: 14/4/1448 AH.

=== Damage assessment ===
Assessment DA-51090 of 2026-07-22 for the insured's vehicle: repair cost SR 4,150.
The assessor has signed this report.

=== Claim and document log ===
The claim was first notified on 2026-07-19, by the claim form.
The claim form carries the date 2026-07-19.
Document log, Accident report: received.
Document log, Vehicle registration: received.
Driving licence copy: received.
Damage photos: unreadable.
Document log, Damage assessment report: received.

=== Policy schedule ===
Comprehensive (COMP) policy no. OMI-2049971. Period of cover: 2026-01-27 to 2027-01-26.
The insured is Saad.
Named driver(s): Mohammed.
Chevrolet Tahoe 2021, plate DLE 9612. Sum insured 136,000 SAR. Deductible 1,500 SAR.

=== Policy endorsement ===
Endorsement E-742, issued 20 May 2026, effective 7 June 2026.
Deductible endorsement: the deductible is now SAR 1,500.
Applies to the whole policy.

=== Accident report ===
Report NJ-84089003 by Najm. Accident date: 2026-07-19.
Vehicle of the insured in this accident: plate DLE 9612.
Driver of this vehicle: Majed (a relative of the insured).
Other party: identified, no insurance.
Fault share of the insured's vehicle: 25%.

=== Other correspondence ===
Note from the garage: work can start as soon as the insurer agrees. The front bumper is in stock, the headlight must be ordered.
```

My answer:

## dev-L7-0008

```text
=== Customer message ===
The other side is claiming against my policy OMI-9762760. Please decide the claim named in this file.
All the required documents are with you.

=== Damage assessment ===
Assessment DA-63370 of 2026-05-23 for Khalid's vehicle: repair cost SR 81,000.
Signed by the assessor.

=== Policy endorsement ===
Endorsement E-744. Effective date: 2026-06-26. Issued on 2026-06-20.
Reporting window endorsement: claims may be reported within 30 days of the accident.
This endorsement is for the whole policy.

=== Policy endorsement ===
Endorsement E-495. Effective date: 20 May 2026. Issued on 16 May 2026.
Reporting window endorsement: claims may be reported within 30 days of the accident.
This endorsement is for the whole policy.
Endorsement E-495 was cancelled with effect from 12 June 2026.

=== Policy endorsement ===
Endorsement E-731. Effective date: 2026-04-18. Issued on 2026-04-18.
Third-party limit endorsement. New limit per accident: 28,000 SAR.
Applies to the whole policy.

=== Accident report ===
Traffic Police, report no. TP-82254785. The accident happened on 2026-05-20.
The insured's vehicle involved had plate VDG 6960.
Driver of this vehicle: Dana (the insured).
The other party was identified and has insurance.
Fault share of the insured's vehicle: 75%.

=== Other correspondence ===
Call note: the customer asked how long a decision takes and was told to wait for the decision.

=== Policy schedule ===
Comprehensive (COMP) policy no. OMI-9762760. Period of cover: 2025-08-20 to 2026-08-19.
The insured is Dana.
Named driver(s): Majed.
Vehicle VDG 6960 (Kia K5 2023): sum insured SR 155,000, deductible SR 1,500.
The third-party limit is SR 40,000 per accident.

=== Third-party claims from this accident ===
The claim to decide now is the third-party claim of Khalid.

=== Claim and document log ===
First notice of this claim logged on 27 May 2026 (by the claim form).
The claim form carries the date 27 May 2026.
Accident report: received.
Document log, Vehicle registration: received.
Document log, Driving licence copy: received.
Damage photos: received.
Document log, Damage assessment report: received.

=== Driving licence record ===
Licence holder: Dana, born 12 Feb 1981. Licence expiry: 2027-09-14.

=== Policy endorsement ===
Endorsement E-803, issued 1 June 2026, effective 15 June 2026.
Third-party limit endorsement: the third-party limit per accident is now SAR 60,000.
Applies to the whole policy.
```

My answer:

## dev-L7-0009

```text
=== Customer message ===
I am writing about the damage to my own car, policy OMI-3992022. How much will be paid?
I have already sent all the documents you need.

=== Policy endorsement ===
Endorsement E-862. Effective date: 12 Jun 2026. Issued on 2026-05-24.
Young driver endorsement: deductible SR 2,500 when the driver is under 25.
Applies to the whole policy.

=== Accident report ===
Report TP-77109936 by Traffic Police. Accident date: 2026-06-14.
Vehicle of the insured in this accident: plate BJH 1711.
Driver of this vehicle: Maha (a relative of the insured).
The other party was identified and has insurance.
Fault share of the insured's vehicle: 75%.
Note: the trip was a medical emergency.

=== Policy endorsement ===
Endorsement E-843. Effective date: 22 May 2026. Issued on 10 May 2026.
Named drivers only endorsement. No one but the insured and the named drivers is authorised.
This endorsement is for the whole policy.

=== Policy schedule ===
Comprehensive (COMP) policy no. OMI-3992022. Period of cover: 4 Apr 2026 to 3 Apr 2027.
The insured is Faisal.
Named on this policy as driver(s): Lama.
Vehicle BJH 1711 (Toyota Camry 2021): sum insured SR 42,000, deductible SR 1,000.

=== Damage assessment ===
Damage assessment DA-37026, dated 2026-06-18. Repair cost of the insured's vehicle: 4,150 SAR.
The assessor has signed this report.

=== Policy endorsement ===
Endorsement E-231. Effective date: 27/12/1447 AH. Issued on 7 Jun 2026.
Young driver endorsement. Deductible for drivers under 25: 5,000 SAR.
Applies to the whole policy.

=== Claim and document log ===
First notice of this claim logged on 18 June 2026 (by the claim form).
Claim form dated 18 June 2026.
Accident report: received.
Vehicle registration: received.
Driving licence copy: received.
Damage photos: received.
Damage assessment report: received.

=== Driving licence record ===
Licence holder: Maha, born 3 Feb 2007. Licence expiry: 2028-02-23.
```

My answer:

## dev-L7-0010

```text
=== Customer message ===
I am writing about the damage to my own car, policy OMI-7214878. How much will be paid?
All the required documents are with you.

=== Driving licence record ===
Driving licence of Dana. Date of birth 12 Jan 1979. Expiry date 2028-02-14.

=== Policy endorsement ===
Endorsement E-618. Effective date: 2026-05-17. Issued on 4 May 2026.
Reporting window endorsement: claims may be reported within 20 days of the accident.
This endorsement is for the whole policy.

=== Claim and document log ===
The claim was first notified on 2026-05-27, by the claim form.
The claim form carries the date 2026-05-27.
Document log, Accident report: received.
Document log, Vehicle registration: received.
Document log, Driving licence copy: unreadable.
Damage photos: received.
Document log, Damage assessment report: received.

=== Damage assessment ===
Damage assessment DA-71926, dated 2026-05-30. Repair cost of the insured's vehicle: 75,350 SAR.
The assessor has signed this report.

=== Policy schedule ===
Comprehensive (COMP) policy no. OMI-7214878. Period of cover: 21 November 2025 to 20 November 2026.
The insured is Nasser.
Named on this policy as driver(s): Majed.
Vehicle ETN 1240 (Chevrolet Tahoe 2021): sum insured SAR 88,000, deductible SAR 1,000.

=== Policy endorsement ===
Endorsement E-474, issued 11 May 2026, effective 27 May 2026.
Named drivers only endorsement: only the insured and the named drivers may drive.
Applies to the whole policy.

=== Accident report ===
Najm, report no. NJ-58175627. The accident happened on 27 May 2026.
The insured's vehicle involved had plate ETN 1240.
This vehicle was driven by Dana (a driver sponsored by the insured).
The other party was identified and has insurance.
The insured's side is 100% at fault.
The officer recorded that the trip was a medical emergency.
```

My answer:

## dev-L8-0001

```text
=== رسالة العميل ===
أرجو البت في المطالبة عن أضرار سيارتي على الوثيقة OMI-2658518 وإبلاغي بالمبلغ الذي سيُدفع.

=== تقرير الحادث ===
التقرير TP-61398031 الصادر عن المرور. تاريخ الحادث: 17/06/2026.
مركبة المؤمَّن له في هذا الحادث: لوحة HTE 4586.
سائق هذه المركبة: سارة (من أقارب المؤمَّن له).
صدم وهروب: الطرف الآخر مجهول.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 2026-06-22 (عبر نموذج المطالبة).
نموذج المطالبة مؤرخ في 2026-06-22.
تقرير الحادث: تم الاستلام.
استمارة المركبة: تم الاستلام.
صورة رخصة القيادة: تم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.

=== مراسلات أخرى ===
عرض سعر من ورشة الرمال: إصلاح الأضرار كاملة بمبلغ 88,650 ريال شامل القطع. العرض صالح لمدة 14 يومًا.

=== مراسلات أخرى ===
رسالة من الورشة: يمكن بدء العمل فور موافقة الشركة. الصدام الأمامي متوفر، والمصباح يحتاج إلى طلب.

=== تقييم الأضرار ===
التقييم DA-99067 بتاريخ 30/06/2026 لمركبة المؤمَّن له: تكلفة الإصلاح 134,000 ريال.
مسودة غير موقَّعة من المقيّم.

=== سجل رخصة القيادة ===
حامل الرخصة: سارة، تاريخ الميلاد 6 يونيو 1993، تاريخ انتهاء الرخصة 20/06/2028.

=== المطالبات السابقة على الوثيقة ===
CLM-11467: أضرار ذاتية، المركبة HTE 4586، تاريخ الحادث 21/10/2025، الحالة مدفوعة، دُفع 19,000 ريال.
CLM-86398: أضرار ذاتية، المركبة HTE 4586، تاريخ الحادث 26/10/2025، الحالة مدفوعة، دُفع 2,200 ريال.
CLM-18151: مطالبة طرف ثالث، المركبة HTE 4586، تاريخ الحادث 21/11/2025، الحالة مدفوعة، دُفع 13,550 ريال.

=== جدول الوثيقة ===
الوثيقة OMI-2658518، تأمين شامل (COMP)، سارية من 27 أغسطس 2025 إلى 26 أغسطس 2026.
المؤمَّن له: لمى.
السائقون المسمَّون: محمد.
المركبة ZXN 4810 (Kia K5 2023): مبلغ التأمين 35,000 ريال، ومبلغ التحمل 2,000 ريال.
المركبة HTE 4586 (Hyundai Accent 2019): مبلغ التأمين 149,000 ريال، ومبلغ التحمل 1,500 ريال.
المركبة NZR 1870 (GMC Yukon 2020): مبلغ التأمين 98,000 ريال، ومبلغ التحمل 1,000 ريال.

=== تقييم الأضرار ===
التقييم DA-61616 بتاريخ 22 يونيو 2026 لمركبة المؤمَّن له: تكلفة الإصلاح 90,100 ريال.
موقَّع من المقيّم.
```

My answer:

## dev-L8-0002

```text
=== رسالة العميل ===
رُفعت مطالبة من الغير على وثيقتي OMI-4261039. أرجو البت في المطالبة المحددة في هذا الملف.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 7 يوليو 2026 (عبر الهاتف).
نموذج المطالبة مؤرخ في 24 يوليو 2026.
تقرير الحادث: تم الاستلام.
استمارة المركبة: تم الاستلام.
صورة رخصة القيادة: تم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.

=== تقييم الأضرار ===
الملحق التكميلي DA-54674 بتاريخ 13/07/2026 للتقييم DA-19460: أضرار مخفية إضافية في مركبة ريم بمبلغ 12,050 ريال.
موقَّع من المقيّم.

=== مراسلات أخرى ===
عرض تجديد: جدّد مبكرًا واحصل على المساعدة على الطريق مجانًا. لا يغيّر هذا العرض الوثيقة الحالية.

=== تقييم الأضرار ===
التقييم DA-29835 بتاريخ 16 يوليو 2026 لمركبة ريم: تكلفة الإصلاح 47,650 ريال.
يحل هذا التقييم محل DA-19460.
موقَّع من المقيّم.

=== سجل رخصة القيادة ===
حامل الرخصة: حصة، تاريخ الميلاد 25 فبراير 1971، تاريخ انتهاء الرخصة 13 يوليو 2028.

=== تقييم الأضرار ===
الملحق التكميلي DA-76233 بتاريخ 2026-07-19 للتقييم DA-29835: أضرار مخفية إضافية في مركبة ريم بمبلغ 15,300 ريال.
موقَّع من المقيّم.

=== تقرير الحادث ===
التقرير TP-52669513 الصادر عن المرور. تاريخ الحادث: 4 يوليو 2026.
مركبة المؤمَّن له في هذا الحادث: لوحة UAN 6902.
سائق هذه المركبة: حصة (المؤمَّن له).
الطرف الآخر: معروف ومؤمَّن عليه.
نسبة خطأ جانب المؤمَّن له: 50%.

=== جدول الوثيقة ===
الوثيقة OMI-4261039، تأمين شامل (COMP)، سارية من 6 أبريل 2026 إلى 5 أبريل 2027.
المؤمَّن له: حصة.
السائقون المسمَّون: ناصر.
المركبة UAN 6902 (Toyota Camry 2021): مبلغ التأمين 116,000 ريال، ومبلغ التحمل 500 ريال.
المركبة DEX 1813 (Mazda 6 2019): مبلغ التأمين 122,000 ريال، ومبلغ التحمل 1,000 ريال.
المركبة ATG 1992 (Chevrolet Tahoe 2021): مبلغ التأمين 101,000 ريال، ومبلغ التحمل 1,500 ريال.
حد مسؤولية الغير للحادث الواحد: 89,000 ريال.

=== تقييم الأضرار ===
التقييم DA-19460 بتاريخ 8 يوليو 2026 لمركبة ريم: تكلفة الإصلاح 55,400 ريال.
موقَّع من المقيّم.

=== اعتراض على تقرير الحادث ===
الاعتراض على التقرير TP-52669513: قرار نهائي بتاريخ 11 يوليو 2026. نسبة خطأ جانب المؤمَّن له 75%.

=== مراسلات أخرى ===
إيصال سحب: نُقلت المركبة إلى ساحة الورشة، ودفع العميل الأجرة نقدًا.

=== مطالبات الغير عن هذا الحادث ===
المطالبة المطلوب البت فيها الآن هي مطالبة الطرف الثالث ريم.
مطالبة إضافية عن الحادث نفسه باسم هيا، والأضرار وفق تقييم موقَّع: 40,650 ريال.
مطالبة إضافية عن الحادث نفسه باسم لمى، والأضرار وفق تقييم موقَّع: 45,200 ريال.
مطالبة إضافية عن الحادث نفسه باسم تركي، والأضرار وفق تقييم موقَّع: 57,150 ريال.
```

My answer:

## dev-L8-0003

```text
=== رسالة العميل ===
أرجو البت في المطالبة عن أضرار سيارتي على الوثيقة OMI-8933694 وإبلاغي بالمبلغ الذي سيُدفع.
أرسلت إليكم جميع المستندات المطلوبة.

=== مراسلات أخرى ===
ملاحظة مكالمة: سأل العميل عن مدة اتخاذ القرار، وطُلب منه انتظار القرار.

=== تقييم الأضرار ===
التقييم DA-77406 بتاريخ 22/02/2026 لمركبة المؤمَّن له: تكلفة الإصلاح 24,950 ريال.
موقَّع من المقيّم.

=== جدول الوثيقة ===
الوثيقة OMI-8933694، تأمين شامل (COMP)، سارية من 19 نوفمبر 2025 إلى 18 نوفمبر 2026.
المؤمَّن له: تركي.
السائقون المسمَّون: سعد.
المركبة ZKX 3322 (GMC Yukon 2020): مبلغ التأمين 31,000 ريال، ومبلغ التحمل 1,500 ريال.

=== مراسلات أخرى ===
عرض تجديد: جدّد مبكرًا واحصل على المساعدة على الطريق مجانًا. لا يغيّر هذا العرض الوثيقة الحالية.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 20/02/2026 (عبر التطبيق).
نموذج المطالبة مؤرخ في 10 مارس 2026.
تقرير الحادث: تم الاستلام.
استمارة المركبة: تم الاستلام.
صورة رخصة القيادة: تم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.

=== سجل رخصة القيادة ===
حامل الرخصة: تركي، تاريخ الميلاد 1 فبراير 1989، تاريخ انتهاء الرخصة 14/06/2028.

=== تقرير الحادث ===
التقرير NJ-31400471 الصادر عن نجم. تاريخ الحادث: 2026-02-18.
مركبة المؤمَّن له في هذا الحادث: لوحة ZKX 3322.
سائق هذه المركبة: تركي (المؤمَّن له).
الطرف الآخر: معروف ومؤمَّن عليه.
نسبة خطأ جانب المؤمَّن له: 0%.

=== تقييم الأضرار ===
التقييم DA-39090 بتاريخ 6 مارس 2026 لمركبة المؤمَّن له: تكلفة الإصلاح 24,700 ريال.
مسودة غير موقَّعة من المقيّم.

=== المطالبات السابقة على الوثيقة ===
CLM-23488: أضرار ذاتية، المركبة ZKX 3322، تاريخ الحادث 5 ديسمبر 2025، الحالة مدفوعة، دُفع 8,950 ريال.
```

My answer:

## dev-L8-0004

```text
=== Customer message ===
The other side is claiming against my policy OMI-1921498. Please decide the claim named in this file.

=== Damage assessment ===
Assessment DA-36914 of 2026-07-15 for Noura's vehicle: repair cost SR 1,200.
The assessor has signed this report.

=== Damage assessment ===
Assessment DA-57613 of 2026-07-21 for Noura's vehicle: repair cost SR 500.
This assessment replaces DA-36914.
Signed by the assessor.

=== Policy schedule ===
Policy OMI-1921498, comprehensive (COMP), in force from 2026-03-21 to 2027-03-20.
Insured: Hessa.
Named on this policy as driver(s): Haya.
Vehicle HRG 3902 (Kia K5 2023): sum insured SR 45,000, deductible SR 1,500.
Vehicle XUS 6757 (GMC Yukon 2020): sum insured SR 65,000, deductible SR 2,000.
The third-party limit is SR 58,000 per accident.

=== Accident report ===
Traffic Police, report no. TP-94647829. The accident happened on 13 July 2026.
The insured's vehicle involved had plate HRG 3902.
This vehicle was driven by Hessa (the insured).
Other party: identified and insured.
The insured's side is 75% at fault.

=== Driving licence record ===
Licence holder: Hessa, born 1972-01-22. Licence expiry: 2028-02-18.

=== Third-party claims from this accident ===
The claim to decide now is the third-party claim of Noura.
Nasser also claims for the same accident; signed assessment of the damage: SR 40,350.
Another claim from the same accident: Lama, damage SR 42,200 (signed assessment).

=== Claim and document log ===
First notice of this claim logged on 20 July 2026 (by phone).
The claim form carries the date 6 August 2026.
Document log, Accident report: received.
Vehicle registration: received.
Driving licence copy: received.
Damage photos: received.
Document log, Damage assessment report: received.

=== Other correspondence ===
Towing receipt: the vehicle was taken to the garage yard. The towing company was paid in cash by the customer.
```

My answer:

## dev-L8-0005

```text
=== Customer message ===
I am writing about the damage to my own car, policy OMI-5974714. How much will be paid?

=== Earlier claims on this policy ===
Claim CLM-77085, accident on 11 Feb 2025, vehicle EGA 3457, third-party claim. Status: withdrawn. Amount: SR 12,150 had been claimed.
CLM-38593: own damage, vehicle EGA 3457, accident 5 Aug 2025, status open, SR 6,700 reserved.
CLM-24514: own damage, vehicle EGA 3457, accident 2025-09-26, status paid, SR 8,400 paid.
Claim CLM-96574, accident on 2 Jan 2026, vehicle EGA 3457, third-party claim. Status: paid. Amount: SR 20,600 paid.
CLM-70404: own damage, vehicle EGA 3457, accident 6 Jan 2026, status paid, SR 8,800 paid.

=== Claim and document log ===
First notice of this claim logged on 2026-02-13 (by the claim form).
The claim form carries the date 2026-02-13.
Document log, Accident report: received.
Vehicle registration: received.
Document log, Driving licence copy: received.
Damage photos: received.
Damage assessment report: received.

=== Objection to the accident report ===
Objection to report TP-75722345: final decision dated 2026-02-13. The insured's side is 50% at fault.

=== Policy schedule ===
Policy OMI-5974714, comprehensive (COMP), in force from 2025-07-20 to 2026-07-19.
The insured is Mohammed.
Named on this policy as driver(s): Maha.
Vehicle RTZ 7658 (GMC Yukon 2020): sum insured SR 135,000, deductible SR 2,000.
Vehicle EVZ 4795 (Lexus ES 2022): sum insured SR 74,000, deductible SR 1,500.
Mazda 6 2019, plate EGA 3457. Sum insured SR 69,000. Deductible SR 1,000.

=== Driving licence record ===
Driving licence of Mohammed. Date of birth 19 January 1998. Expiry date 22 December 2027.

=== Accident report ===
Traffic Police, report no. TP-75722345. The accident happened on 6 Feb 2026.
The insured's vehicle involved had plate EGA 3457.
Driver of this vehicle: Mohammed (the insured).
Other party: identified and insured.
The insured's side is 25% at fault.

=== Damage assessment ===
Assessment DA-23315 of 9 Feb 2026 for the insured's vehicle: repair cost 7,000 SAR.
Signed by the assessor.
```

My answer:

## dev-L8-0006

```text
=== Customer message ===
I am writing about the damage to my own car, policy OMI-5118127. How much will be paid?
I have already sent all the documents you need.

=== Driving licence record ===
Licence holder: Maha, born 1 February 1975. Licence expiry: 31 December 2027.

=== Claim and document log ===
The claim was first notified on 3 Jul 2026, by the claim form.
Claim form dated 3 Jul 2026.
Accident report: received.
Document log, Vehicle registration: received.
Driving licence copy: received.
Damage photos: received.
Document log, Damage assessment report: received.

=== Accident report ===
Report NJ-58669816 by Najm. Accident date: 3 Jul 2026.
Vehicle of the insured in this accident: plate UZX 1400.
This vehicle was driven by Maha (a relative of the insured).
Other party: identified and insured.
The insured's side is 50% at fault.

=== Earlier claims on this policy ===
CLM-55282: own damage, vehicle UZX 1400, accident 2025-03-26, status withdrawn, 17,850 SAR had been claimed.
CLM-57022: own damage, vehicle UZX 1400, accident 2026-02-16, status paid, 23,350 SAR paid.

=== Policy schedule ===
Comprehensive (COMP) policy no. OMI-5118127. Period of cover: 2026-01-17 to 2027-01-16.
The insured is Khalid.
Named on this policy as driver(s): Noura.
GMC Yukon 2020, plate XNZ 6298. Sum insured SR 93,000. Deductible SR 2,000.
Kia K5 2023, plate UZX 1400. Sum insured SR 93,000. Deductible SR 2,000.

=== Objection to the accident report ===
Objection to report NJ-58669816: final decision dated 11 July 2026. The insured's side is 75% at fault.

=== Damage assessment ===
Damage assessment DA-99100, dated 7 Jul 2026. Repair cost of the insured's vehicle: SR 48,250.
The assessor has signed this report.

=== Damage assessment ===
Damage assessment DA-15961, dated 13 July 2026. Repair cost of the insured's vehicle: SAR 56,800.
It replaces assessment DA-99100.
Signed by the assessor.

=== Other correspondence ===
Quote from Al-Rimal Garage: full repair of the damage for SAR 63,900, parts included. Valid for 14 days.
```

My answer:

## dev-L8-0007

```text
=== Customer message ===
Please decide the claim for the damage to my own car under policy OMI-2917542 and tell me what you will pay.
I have already sent all the documents you need.

=== Accident report ===
Najm, report no. NJ-90575464. The accident happened on 6 Jul 2026.
The insured's vehicle involved had plate LVR 6299.
This vehicle was driven by Mohammed (a driver sponsored by the insured).
The other party was identified and has insurance.
The insured's side is 75% at fault.

=== Claim and document log ===
First notice of this claim logged on 11 July 2026 (by the mobile app).
The claim form carries the date 26 July 2026.
Document log, Accident report: received.
Vehicle registration: received.
Document log, Driving licence copy: received.
Document log, Damage photos: unreadable.
Damage assessment report: received.

=== Damage assessment ===
Assessment DA-31174 of 8 July 2026 for the insured's vehicle: repair cost SAR 1,550.
Signed by the assessor.

=== Damage assessment ===
Supplement DA-38872 of 2026-07-14 to assessment DA-31174: further hidden damage to the insured's vehicle, SR 850.
The assessor has signed this report.

=== Damage assessment ===
Damage assessment DA-91369, dated 2026-07-17. Repair cost of the insured's vehicle: SR 1,650.
It replaces assessment DA-31174.
The assessor has signed this report.

=== Earlier claims on this policy ===
Claim CLM-22306, accident on 12 Oct 2025, vehicle LVR 6299, own damage. Status: denied. Amount: SR 13,650 had been claimed.
Claim CLM-33057, accident on 2026-04-14, vehicle LVR 6299, own damage. Status: paid. Amount: SR 11,200 paid.
CLM-93382: own damage, vehicle LVR 6299, accident 2026-04-20, status paid, SR 11,350 paid.
CLM-27786: own damage, vehicle RHV 5831, accident 2026-06-20, status paid, SR 13,250 paid.
Claim CLM-80622, accident on 2026-06-28, vehicle LVR 6299, own damage. Status: paid. Amount: SR 17,600 paid.

=== Policy schedule ===
Comprehensive (COMP) policy no. OMI-2917542. Period of cover: 2026-03-27 to 2027-03-26.
Insured: Haya.
Named driver(s): Omar.
Lexus ES 2022, plate LVR 6299. Sum insured 78,000 SAR. Deductible 1,000 SAR.
Hyundai Accent 2019, plate RHV 5831. Sum insured 157,000 SAR. Deductible 1,500 SAR.

=== Other correspondence ===
Note from the garage: work can start as soon as the insurer agrees. The front bumper is in stock, the headlight must be ordered.

=== Driving licence record ===
Licence holder: Mohammed, born 1988-03-26. Licence expiry: 11 Oct 2028.
```

My answer:

## dev-L8-0008

```text
=== Customer message ===
Please decide the claim for the damage to my own car under policy OMI-1263461 and tell me what you will pay.
I have already sent all the documents you need.

=== Objection to the accident report ===
Final decision of 10 Aug 2026 on the objection to report NJ-19525721: fault share of the insured's side 100%.

=== Claim and document log ===
The claim was first notified on 4 Aug 2026, by phone.
Claim form dated 2026-08-24.
Document log, Accident report: received.
Document log, Vehicle registration: received.
Driving licence copy: received.
Damage photos: received.
Damage assessment report: received.

=== Damage assessment ===
Supplement DA-79654 of 2026-08-15 to assessment DA-54036: further hidden damage to the insured's vehicle, SR 6,250.
Signed by the assessor.

=== Damage assessment ===
Damage assessment DA-95442, dated 4 August 2026. Repair cost of the insured's vehicle: SAR 22,450.
Signed by the assessor.

=== Driving licence record ===
Licence holder: Majed, born 1981-06-27. Licence expiry: 2 Dec 2027.

=== Policy schedule ===
Policy OMI-1263461, comprehensive (COMP), in force from 2026-03-19 to 2027-03-18.
The insured is Majed.
Named on this policy as driver(s): Sara.
Nissan Patrol 2022, plate NSK 3393. Sum insured SR 38,000. Deductible SR 1,000.

=== Damage assessment ===
Assessment DA-54036 of 12 August 2026 for the insured's vehicle: repair cost SAR 32,850.
It replaces assessment DA-95442.
The assessor has signed this report.

=== Damage assessment ===
Supplement DA-70723 of 9 Aug 2026 to assessment DA-95442: further hidden damage to the insured's vehicle, SR 4,650.
Signed by the assessor.

=== Accident report ===
Najm, report no. NJ-19525721. The accident happened on 2 Aug 2026.
The insured's vehicle involved had plate NSK 3393.
Driver of this vehicle: Majed (the insured).
Other party: identified and insured.
Fault share of the insured's vehicle: 75%.

=== Earlier claims on this policy ===
CLM-87403: own damage, vehicle NSK 3393, accident 9 Apr 2026, status denied, 19,100 SAR had been claimed.
```

My answer:

## dev-L8-0009

```text
=== Customer message ===
I am writing about the damage to my own car, policy OMI-9587826. How much will be paid?
I was driving the car myself.
I have already sent all the documents you need.

=== Claim and document log ===
The claim was first notified on 3 Sep 2026, by the claim form.
Claim form dated 3 Sep 2026.
Document log, Accident report: received.
Vehicle registration: received.
Driving licence copy: received.
Damage photos: missing.
Damage assessment report: received.

=== Earlier claims on this policy ===
CLM-75123: own damage, vehicle DZV 3255, accident 27 November 2025, status paid, SAR 24,500 paid.
CLM-26659: third-party claim, vehicle DZV 3255, accident 13 August 2026, status paid, SAR 13,300 paid.
CLM-31205: own damage, vehicle DZV 3255, accident 17 August 2026, status denied, SAR 7,850 had been claimed.
Claim CLM-27583, accident on 24 August 2026, vehicle DZV 3255, own damage. Status: paid. Amount: SAR 2,150 paid.

=== Objection to the accident report ===
On 9 September 2026 the insured objected to report TP-39279850 and asked for a share of 25%. The objection is pending.

=== Accident report ===
Report TP-39279850 by Traffic Police. Accident date: 2 Sep 2026.
Vehicle of the insured in this accident: plate DZV 3255.
Driver of this vehicle: Haya (a relative of the insured).
Other party: identified, no insurance.
Fault share of the insured's vehicle: 75%.

=== Driving licence record ===
Licence holder: Haya, born 12 August 1973. Licence expiry: 10 June 2028.

=== Policy schedule ===
Policy OMI-9587826, comprehensive (COMP), in force from 1 Jul 2026 to 2027-06-30.
Insured: Majed.
Named on this policy as driver(s): Lama.
Vehicle DZV 3255 (Nissan Patrol 2022): sum insured 103,000 SAR, deductible 1,000 SAR.
Vehicle ZDE 4231 (Toyota Camry 2021): sum insured 63,000 SAR, deductible 1,500 SAR.
GMC Yukon 2020, plate UXS 3639. Sum insured 50,000 SAR. Deductible 1,000 SAR.

=== Damage assessment ===
Supplementary assessment DA-13039, dated 12 Sep 2026, supplements DA-51839. Extra repair cost of the insured's vehicle: SR 750.
Signed by the assessor.

=== Damage assessment ===
Assessment DA-51839 of 5 Sep 2026 for the insured's vehicle: repair cost SR 400.
The assessor has signed this report.
```

My answer:

## dev-L8-0010

```text
=== Customer message ===
I am writing about the damage to my own car, policy OMI-6895682. How much will be paid?
All the required documents are with you.

=== Damage assessment ===
Supplement DA-31674 of 12 May 2026 to assessment DA-12396: further hidden damage to the insured's vehicle, 14,250 SAR.
The assessor has signed this report.

=== Accident report ===
Traffic Police, report no. TP-48229797. The accident happened on 2 May 2026.
The insured's vehicle involved had plate SGT 7665.
Driver of this vehicle: Sara (a relative of the insured).
The other vehicle hit this vehicle and fled; its driver is unknown.

=== Claim and document log ===
The claim was first notified on 3 May 2026, by the mobile app.
Claim form dated 2026-05-18.
Accident report: received.
Document log, Vehicle registration: received.
Driving licence copy: received.
Damage photos: received.
Damage assessment report: received.

=== Policy schedule ===
Policy OMI-6895682, comprehensive (COMP), in force from 8 Sep 2025 to 7 Sep 2026.
The insured is Mohammed.
Named driver(s): Dana.
Vehicle ABJ 9428 (Lexus ES 2022): sum insured 32,000 SAR, deductible 1,500 SAR.
Vehicle SGT 7665 (Toyota Camry 2021): sum insured 90,000 SAR, deductible 1,500 SAR.

=== Driving licence record ===
Driving licence of Sara. Date of birth 29 April 1992. Expiry date 18 November 2027.

=== Earlier claims on this policy ===
Claim CLM-13418, accident on 2025-09-19, vehicle SGT 7665, own damage. Status: open. Amount: 13,850 SAR reserved.

=== Other correspondence ===
Email from the broker: my client has been loyal for 3 years and expects approval in full. I trust there will be no deductions.

=== Damage assessment ===
Damage assessment DA-12396, dated 4 May 2026. Repair cost of the insured's vehicle: 41,700 SAR.
The assessor has signed this report.
```

My answer:

## dev-L9-0001

```text
=== رسالة العميل ===
أرجو البت في المطالبة عن أضرار سيارتي على الوثيقة OMI-2965760 وإبلاغي بالمبلغ الذي سيُدفع.

=== سجل رخصة القيادة ===
حامل الرخصة: تركي، تاريخ الميلاد 13/04/2007، تاريخ انتهاء الرخصة 28/06/2028.

=== Policy endorsement ===
Endorsement E-859, issued 5 Sep 2026, effective 5 Sep 2026.
Young driver endorsement. Deductible for drivers under 25: 2,500 SAR.
This endorsement is for the whole policy.
Cancellation: endorsement E-859 ends on 2026-09-20, the cancellation date.

=== Other correspondence ===
Renewal offer: renew early and get roadside assistance free. This offer does not change the current policy.

=== Damage assessment ===
Assessment DA-20838 of 16 September 2026 for the insured's vehicle: repair cost SAR 151,650.
The assessor has not signed this report.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 8 سبتمبر 2026 (عبر نموذج المطالبة).
نموذج المطالبة مؤرخ في 8 سبتمبر 2026.
تقرير الحادث: تم الاستلام.
استمارة المركبة: تم الاستلام.
صورة رخصة القيادة: تم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.

=== ملحق الوثيقة ===
الملحق E-675، صدر في 2026-08-16، ويسري من 19/3/1448هـ.
ملحق السائق الشاب: مبلغ التحمل 4,000 ريال إذا كان عمر السائق أقل من 25 سنة.
يسري على الوثيقة كاملة.

=== Policy endorsement ===
Endorsement E-637, issued 2026-08-20, effective 2026-08-20.
Named drivers only endorsement: only the insured and the named drivers may drive.
This endorsement is for the whole policy.

=== مراسلات أخرى ===
بريد من الوسيط: موكلي عميل لديكم منذ 5 سنوات وينتظر الموافقة على كامل المبلغ دون أي خصم.

=== مراسلات أخرى ===
عرض سعر من ورشة الرمال: إصلاح الأضرار كاملة بمبلغ 66,250 ريال شامل القطع. العرض صالح لمدة 14 يومًا.

=== جدول الوثيقة ===
الوثيقة OMI-2965760، تأمين شامل (COMP)، سارية من 2026-02-16 إلى 2027-02-15.
المؤمَّن له: تركي.
السائقون المسمَّون: نورة.
المركبة JGZ 1552 (GMC Yukon 2020): مبلغ التأمين 140,000 ريال، ومبلغ التحمل 1,000 ريال.

=== Damage assessment ===
Assessment DA-94865 of 9 Sep 2026 for the insured's vehicle: repair cost SR 106,650.
The assessor has signed this report.

=== مراسلات أخرى ===
إيصال سحب: نُقلت المركبة إلى ساحة الورشة، ودفع العميل الأجرة نقدًا.

=== Accident report ===
Report NJ-24794963 by Najm. Accident date: 5 Sep 2026.
Vehicle of the insured in this accident: plate JGZ 1552.
Driver of this vehicle: Turki (the insured).
Other party: identified and insured.
Fault share of the insured's vehicle: 100%.
The officer recorded that the trip was a medical emergency.

=== مراسلات أخرى ===
ملاحظة مكالمة: سأل العميل عن مدة اتخاذ القرار، وطُلب منه انتظار القرار.

=== Earlier claims on this policy ===
CLM-54618: own damage, vehicle JGZ 1552, accident 2025-12-23, status paid, 23,200 SAR paid.
CLM-27851: own damage, vehicle JGZ 1552, accident 2026-05-21, status paid, 18,500 SAR paid.
CLM-77063: own damage, vehicle JGZ 1552, accident 2026-07-18, status paid, 16,750 SAR paid.
Claim CLM-59391, accident on 2026-07-31, vehicle JGZ 1552, own damage. Status: paid. Amount: 5,300 SAR paid.
```

My answer:

## dev-L9-0002

```text
=== رسالة العميل ===
أرجو البت في المطالبة عن أضرار سيارتي على الوثيقة OMI-1919186 وإبلاغي بالمبلغ الذي سيُدفع.
كنت أقود السيارة بنفسي.

=== Damage assessment ===
Damage assessment DA-55873, dated 14 August 2026. Repair cost of the insured's vehicle: SAR 1,750.
This assessment replaces DA-99382.
The assessor has signed this report.

=== Damage assessment ===
Supplementary assessment DA-73741, dated 2026-08-17, supplements DA-55873. Extra repair cost of the insured's vehicle: 250 SAR.
Signed by the assessor.

=== ملحق الوثيقة ===
الملحق E-469، صدر في 12 أغسطس 2026، ويسري من 10/3/1448هـ.
ملحق إعفاء المطالبة الأولى: لا مبلغ تحمل على المطالبة الأولى.
يخص المركبة URJ 7898 فقط.

=== مراسلات أخرى ===
إيصال سحب: نُقلت المركبة إلى ساحة الورشة، ودفع العميل الأجرة نقدًا.

=== مراسلات أخرى ===
عرض سعر من ورشة الرمال: إصلاح الأضرار كاملة بمبلغ 2,550 ريال شامل القطع. العرض صالح لمدة 14 يومًا.

=== مراسلات أخرى ===
رسالة من الورشة: يمكن بدء العمل فور موافقة الشركة. الصدام الأمامي متوفر، والمصباح يحتاج إلى طلب.

=== Damage assessment ===
Supplement DA-59023 of 11 Aug 2026 to assessment DA-99382: further hidden damage to the insured's vehicle, SR 850.
The assessor has signed this report.

=== تقييم الأضرار ===
التقييم DA-99382 بتاريخ 4 أغسطس 2026 لمركبة المؤمَّن له: تكلفة الإصلاح 2,900 ريال.
موقَّع من المقيّم.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 17 أغسطس 2026 (عبر نموذج المطالبة).
نموذج المطالبة مؤرخ في 17 أغسطس 2026.
تقرير الحادث: تم الاستلام.
استمارة المركبة: تم الاستلام.
صورة رخصة القيادة: تم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.

=== ملحق الوثيقة ===
الملحق E-442، صدر في 11 يونيو 2026، ويسري من 20 يونيو 2026.
ملحق مهلة الإبلاغ: يمكن الإبلاغ خلال 30 يومًا من الحادث.
يسري على الوثيقة كاملة.

=== Accident report ===
Report TP-55732089 by Traffic Police. Accident date: 30 July 2026.
Vehicle of the insured in this accident: plate VNB 3378.
This vehicle was driven by Hessa (a relative of the insured).
The other party was identified and has insurance.
Fault share of the insured's vehicle: 50%.

=== Driving licence record ===
Licence holder: Hessa, born 28 February 2005. Licence expiry: 12 April 2027.

=== Policy endorsement ===
Endorsement E-487. Effective date: 29/1/1448 AH. Issued on 5 Jul 2026.
Young driver endorsement. Deductible for drivers under 25: 3,000 SAR.
This endorsement is for vehicle VNB 3378 only.

=== المطالبات السابقة على الوثيقة ===
CLM-16476: أضرار ذاتية، المركبة VNB 3378، تاريخ الحادث 31 ديسمبر 2024، الحالة مدفوعة، دُفع 6,300 ريال.
CLM-91140: أضرار ذاتية، المركبة VNB 3378، تاريخ الحادث 23 مايو 2026، الحالة مدفوعة، دُفع 25,500 ريال.
CLM-54074: أضرار ذاتية، المركبة URJ 7898، تاريخ الحادث 31 مايو 2026، الحالة مفتوحة، احتياطي 10,900 ريال.

=== مراسلات أخرى ===
عرض تجديد: جدّد مبكرًا واحصل على المساعدة على الطريق مجانًا. لا يغيّر هذا العرض الوثيقة الحالية.

=== اعتراض على تقرير الحادث ===
اعتراض على التقرير TP-55732089 قُدّم في 8 أغسطس 2026 بطلب 25% لجانب المؤمَّن له، ولم يُبتّ فيه بعد.

=== Policy schedule ===
Policy OMI-1919186, comprehensive (COMP), in force from 2025-09-28 to 2026-09-27.
Insured: Yousef.
Named on this policy as driver(s): Saad.
Kia K5 2023, plate URJ 7898. Sum insured 175,000 SAR. Deductible 1,000 SAR.
Hyundai Sonata 2020, plate VNB 3378. Sum insured 64,000 SAR. Deductible 500 SAR.
```

My answer:

## dev-L9-0003

```text
=== رسالة العميل ===
رُفعت مطالبة من الغير على وثيقتي OMI-9675355. أرجو البت في المطالبة المحددة في هذا الملف.
لم أتمكن من الإبلاغ مبكرًا لأن الجهة أصدرت تقرير الحادث متأخرًا.
أرسلت إليكم جميع المستندات المطلوبة.

=== مراسلات أخرى ===
عرض سعر من ورشة الرمال: إصلاح الأضرار كاملة بمبلغ 4,200 ريال شامل القطع. العرض صالح لمدة 14 يومًا.

=== مراسلات أخرى ===
بريد من الوسيط: موكلي عميل لديكم منذ 5 سنوات وينتظر الموافقة على كامل المبلغ دون أي خصم.

=== تقرير الحادث ===
التقرير NJ-57557493 الصادر عن نجم. تاريخ الحادث: 30/07/2026.
مركبة المؤمَّن له في هذا الحادث: لوحة RBG 5201.
سائق هذه المركبة: سارة (المؤمَّن له).
الطرف الآخر: معروف ومؤمَّن عليه.
نسبة خطأ جانب المؤمَّن له: 75%.

=== جدول الوثيقة ===
الوثيقة OMI-9675355، تأمين شامل (COMP)، سارية من 4 ديسمبر 2025 إلى 3 ديسمبر 2026.
المؤمَّن له: سارة.
السائقون المسمَّون: هيا.
المركبة EAK 2377 (Hyundai Accent 2019): مبلغ التأمين 123,000 ريال، ومبلغ التحمل 1,000 ريال.
المركبة AHE 3555 (GMC Yukon 2020): مبلغ التأمين 85,000 ريال، ومبلغ التحمل 1,000 ريال.
المركبة RBG 5201 (Lexus ES 2022): مبلغ التأمين 131,000 ريال، ومبلغ التحمل 500 ريال.
حد مسؤولية الغير للحادث الواحد: 110,000 ريال.

=== تقييم الأضرار ===
الملحق التكميلي DA-82297 بتاريخ 10 أغسطس 2026 للتقييم DA-12482: أضرار مخفية إضافية في مركبة خالد بمبلغ 450 ريال.
موقَّع من المقيّم.

=== Other correspondence ===
Note from the garage: work can start as soon as the insurer agrees. The front bumper is in stock, the headlight must be ordered.

=== ملحق الوثيقة ===
الملحق E-725، صدر في 16 يونيو 2026، ويسري من 23 يونيو 2026.
ملحق حد الغير: أصبح حد مسؤولية الغير للحادث الواحد 119,000 ريال.
يسري على الوثيقة كاملة.

=== ملحق الوثيقة ===
الملحق E-825، صدر في 3 يوليو 2026، ويسري من 16 يوليو 2026.
ملحق حد الغير: أصبح حد مسؤولية الغير للحادث الواحد 49,000 ريال.
يسري على الوثيقة كاملة.

=== Third-party claims from this accident ===
The claim to decide now is the third-party claim of Khalid.
Maha also claims for the same accident; signed assessment of the damage: SR 43,200.
Another claim from the same accident: Mohammed, damage SR 44,800 (signed assessment).
Abeer also claims for the same accident; signed assessment of the damage: SR 30,300.

=== تقييم الأضرار ===
التقييم DA-12482 بتاريخ 3 أغسطس 2026 لمركبة خالد: تكلفة الإصلاح 3,050 ريال.
موقَّع من المقيّم.

=== تقييم الأضرار ===
التقييم DA-29595 بتاريخ 2026-08-14 لمركبة خالد: تكلفة الإصلاح 1,400 ريال.
مسودة غير موقَّعة من المقيّم.

=== Driving licence record ===
Driving licence of Sara. Date of birth 1981-05-31. Expiry date 2028-07-22.

=== Claim and document log ===
The claim was first notified on 2026-08-31, by the claim form.
Claim form dated 2026-08-31.
Accident report: received.
Document log, Vehicle registration: received.
Document log, Driving licence copy: received.
Damage photos: received.
Document log, Damage assessment report: received.
Proof of the reason for late reporting: received.
```

My answer:

## dev-L9-0004

```text
=== Customer message ===
I am writing about the damage to my own car, policy OMI-2409818. How much will be paid?

=== تقييم الأضرار ===
الملحق التكميلي DA-21325 بتاريخ 2026-05-27 للتقييم DA-27963: أضرار مخفية إضافية في مركبة المؤمَّن له بمبلغ 450 ريال.
موقَّع من المقيّم.

=== مراسلات أخرى ===
رسالة من الورشة: يمكن بدء العمل فور موافقة الشركة. الصدام الأمامي متوفر، والمصباح يحتاج إلى طلب.

=== ملحق الوثيقة ===
الملحق E-567، صدر في 2 مايو 2026، ويسري من 3 مايو 2026.
ملحق إعفاء المطالبة الأولى: لا مبلغ تحمل على المطالبة الأولى.
يخص المركبة HVJ 5109 فقط.

=== تقييم الأضرار ===
التقييم DA-33790 بتاريخ 2026-05-16 لمركبة المؤمَّن له: تكلفة الإصلاح 4,300 ريال.
موقَّع من المقيّم.

=== Accident report ===
Report TP-78380498 by Traffic Police. Accident date: 12 May 2026.
Vehicle of the insured in this accident: plate VNX 4246.
This vehicle was driven by Maha (relation to the insured not recorded).
The other party was identified and has insurance.
The insured's side is 100% at fault.

=== Other correspondence ===
Email from the broker: my client has been loyal for 9 years and expects approval in full. I trust there will be no deductions.

=== المطالبات السابقة على الوثيقة ===
CLM-89796: أضرار ذاتية، المركبة VNX 4246، تاريخ الحادث 20/12/2025، الحالة مدفوعة، دُفع 14,050 ريال.
CLM-21458: أضرار ذاتية، المركبة RSH 1274، تاريخ الحادث 4 مايو 2026، الحالة مسحوبة، طُلب 20,150 ريال.

=== Policy endorsement ===
Endorsement E-710, issued 2026-04-22, effective 8 May 2026.
Sum insured endorsement. New sum insured: 84,000 SAR.
This endorsement is for vehicle VNX 4246 only.
Endorsement E-710 was cancelled with effect from 1 Jun 2026.

=== Other correspondence ===
Quote from Al-Rimal Garage: full repair of the damage for SR 5,950, parts included. Valid for 14 days.

=== تقييم الأضرار ===
التقييم DA-27963 بتاريخ 24/05/2026 لمركبة المؤمَّن له: تكلفة الإصلاح 1,200 ريال.
يحل هذا التقييم محل DA-33790.
موقَّع من المقيّم.

=== Driving licence record ===
Licence holder: Maha, born 3 Apr 1988. Licence expiry: 2027-02-16.

=== ملحق الوثيقة ===
الملحق E-820، صدر في 27 أبريل 2026، ويسري من 4 مايو 2026.
ملحق مبلغ التأمين: أصبح مبلغ التأمين 126,000 ريال.
يخص المركبة HVJ 5109 فقط.

=== جدول الوثيقة ===
الوثيقة OMI-2409818، تأمين شامل (COMP)، سارية من 17/11/2025 إلى 16/11/2026.
المؤمَّن له: فيصل.
السائقون المسمَّون: مها وسارة.
المركبة HVJ 5109 (Nissan Patrol 2022): مبلغ التأمين 45,000 ريال، ومبلغ التحمل 500 ريال.
المركبة VNX 4246 (GMC Yukon 2020): مبلغ التأمين 108,000 ريال، ومبلغ التحمل 1,000 ريال.
المركبة RSH 1274 (Hyundai Sonata 2020): مبلغ التأمين 78,000 ريال، ومبلغ التحمل 1,000 ريال.

=== Damage assessment ===
Supplementary assessment DA-51321, dated 2026-05-21, supplements DA-33790. Extra repair cost of the insured's vehicle: SR 600.
Signed by the assessor.

=== Claim and document log ===
The claim was first notified on 2026-05-19, by the claim form.
Claim form dated 2026-05-19.
Document log, Accident report: received.
Vehicle registration: received.
Document log, Driving licence copy: received.
Damage photos: received.
Damage assessment report: received.
```

My answer:

## dev-L9-0005

```text
=== Customer message ===
I am writing about the damage to my own car, policy OMI-2934124. How much will be paid?
I could not report earlier because the authority issued the accident report late.

=== Other correspondence ===
Quote from Al-Rimal Garage: full repair of the damage for 133,800 SAR, parts included. Valid for 14 days.

=== المطالبات السابقة على الوثيقة ===
CLM-22443: أضرار ذاتية، المركبة NVJ 6257، تاريخ الحادث 21/11/2025، الحالة مدفوعة، دُفع 8,100 ريال.
CLM-11972: أضرار ذاتية، المركبة NVJ 6257، تاريخ الحادث 31/01/2026، الحالة مدفوعة، دُفع 2,100 ريال.

=== Policy schedule ===
Policy OMI-2934124, comprehensive (COMP), in force from 2025-10-31 to 2026-10-30.
The insured is Khalid.
Named driver(s): Nasser.
Vehicle NVJ 6257 (Hyundai Sonata 2020): sum insured 137,000 SAR, deductible 1,000 SAR.

=== سجل رخصة القيادة ===
حامل الرخصة: خالد، تاريخ الميلاد 16/06/1976، تاريخ انتهاء الرخصة 16/04/2027.

=== Policy endorsement ===
Endorsement E-126, issued 7 June 2026, effective 7/1/1448 AH.
Reporting window endorsement: claims may be reported within 20 days of the accident.
Applies to the whole policy.

=== Damage assessment ===
Damage assessment DA-15454, dated 3 Aug 2026. Repair cost of the insured's vehicle: 122,900 SAR.
The assessor has signed this report.

=== مراسلات أخرى ===
رسالة من الورشة: يمكن بدء العمل فور موافقة الشركة. الصدام الأمامي متوفر، والمصباح يحتاج إلى طلب.

=== Other correspondence ===
Call note: the customer asked how long a decision takes and was told to wait for the decision.

=== Accident report ===
Report NJ-21011714 by Najm. Accident date: 2026-07-30.
Vehicle of the insured in this accident: plate NVJ 6257.
Driver of this vehicle: Khalid (the insured).
The other party was identified and has insurance.
Fault share of the insured's vehicle: 75%.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 2026-08-27 (عبر نموذج المطالبة).
نموذج المطالبة مؤرخ في 2026-08-27.
تقرير الحادث: تم الاستلام.
استمارة المركبة: تم الاستلام.
صورة رخصة القيادة: تم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.
إثبات سبب تأخر الإبلاغ: مستلم.

=== Objection to the accident report ===
Final decision of 6 August 2026 on the objection to report NJ-21011714: fault share of the insured's side 50%.

=== Objection to the accident report ===
Objection to report NJ-21011714 filed on 18 August 2026, asking for 25% for the insured's side. Not decided yet.

=== تقييم الأضرار ===
الملحق التكميلي DA-82506 بتاريخ 9 أغسطس 2026 للتقييم DA-15454: أضرار مخفية إضافية في مركبة المؤمَّن له بمبلغ 26,850 ريال.
موقَّع من المقيّم.

=== تقييم الأضرار ===
التقييم DA-17923 بتاريخ 13 أغسطس 2026 لمركبة المؤمَّن له: تكلفة الإصلاح 151,400 ريال.
مسودة غير موقَّعة من المقيّم.

=== Other correspondence ===
Email from the broker: my client has been loyal for 7 years and expects approval in full. I trust there will be no deductions.

=== Other correspondence ===
Towing receipt: the vehicle was taken to the garage yard. The towing company was paid in cash by the customer.
```

My answer:

## dev-L9-0006

```text
=== Customer message ===
Please decide the claim for the damage to my own car under policy OMI-2570071 and tell me what you will pay.
I was driving the car myself.
I was in hospital, which is why I reported late.

=== Damage assessment ===
Assessment DA-65658 of 16 June 2026 for the insured's vehicle: repair cost SAR 40,050.
Draft, not signed by the assessor.

=== Policy endorsement ===
Endorsement E-871. Effective date: 4 June 2026. Issued on 28 May 2026.
First claim waiver endorsement: no deductible on the first claim.
Applies to vehicle XAT 4742 only.

=== Policy schedule ===
Policy OMI-2570071, comprehensive (COMP), in force from 2026-01-24 to 2027-01-23.
Insured: Mohammed.
Named on this policy as driver(s): Bandar.
Vehicle RAU 3612 (Lexus ES 2022): sum insured 78,000 SAR, deductible 500 SAR.
Vehicle XAT 4742 (Hyundai Accent 2019): sum insured 54,000 SAR, deductible 1,500 SAR.

=== Policy endorsement ===
Endorsement E-764. Effective date: 6 May 2026. Issued on 22 April 2026.
Young driver endorsement. Deductible for drivers under 25: SAR 3,000.
Applies to vehicle RAU 3612 only.
Cancellation: endorsement E-764 ends on 11 May 2026, the cancellation date.

=== Claim and document log ===
The claim was first notified on 23 June 2026, by the claim form.
Claim form dated 23 June 2026.
Accident report: received.
Vehicle registration: received.
Document log, Driving licence copy: received.
Document log, Damage photos: received.
Damage assessment report: received.
Proof of the reason for late reporting: received.

=== ملحق الوثيقة ===
الملحق E-902، صدر في 2026-06-13، ويسري من 3/1/1448هـ.
ملحق السائقين المسمَّين فقط: لا يحق القيادة إلا للمؤمَّن له والسائقين المسمَّين.
يسري على الوثيقة كاملة.

=== Policy endorsement ===
Endorsement E-479, issued 4 April 2026, effective 4/11/1447 AH.
First claim waiver endorsement: no deductible on the first claim.
This endorsement is for the whole policy.

=== Earlier claims on this policy ===
Claim CLM-32715, accident on 9 August 2025, vehicle RAU 3612, third-party claim. Status: paid. Amount: SAR 9,200 paid.

=== مراسلات أخرى ===
رسالة من الورشة: يمكن بدء العمل فور موافقة الشركة. الصدام الأمامي متوفر، والمصباح يحتاج إلى طلب.

=== Other correspondence ===
Email from the broker: my client has been loyal for 4 years and expects approval in full. I trust there will be no deductions.

=== مراسلات أخرى ===
إيصال سحب: نُقلت المركبة إلى ساحة الورشة، ودفع العميل الأجرة نقدًا.

=== Other correspondence ===
Call note: the customer asked how long a decision takes and was told to wait for the decision.

=== Damage assessment ===
Assessment DA-85442 of 8 Jun 2026 for the insured's vehicle: repair cost SR 30,450.
Signed by the assessor.

=== تقرير الحادث ===
التقرير TP-79071533 الصادر عن المرور. تاريخ الحادث: 4 يونيو 2026.
مركبة المؤمَّن له في هذا الحادث: لوحة RAU 3612.
سائق هذه المركبة: دانة (من العمالة المنزلية لدى المؤمَّن له).
لا يوجد طرف آخر: حادث مركبة واحدة.

=== سجل رخصة القيادة ===
حامل الرخصة: دانة، تاريخ الميلاد 14/01/2002، تاريخ انتهاء الرخصة 27/01/2027.

=== Damage assessment ===
Supplement DA-93125 of 12 June 2026 to assessment DA-85442: further hidden damage to the insured's vehicle, SAR 9,950.
Signed by the assessor.
```

My answer:

## dev-L9-0007

```text
=== Customer message ===
I am writing about the damage to my own car, policy OMI-3918779. How much will be paid?
I was driving the car myself.

=== Damage assessment ===
Supplementary assessment DA-27361, dated 6 Jun 2026, supplements DA-89975. Extra repair cost of the insured's vehicle: 400 SAR.
The assessor has signed this report.

=== Accident report ===
Najm, report no. NJ-19149645. The accident happened on 25 May 2026.
The insured's vehicle involved had plate KDL 5676.
This vehicle was driven by Faisal (relation to the insured not recorded).
Other party: identified and insured.
The insured's side is 100% at fault.

=== مراسلات أخرى ===
رسالة من الورشة: يمكن بدء العمل فور موافقة الشركة. الصدام الأمامي متوفر، والمصباح يحتاج إلى طلب.

=== تقييم الأضرار ===
التقييم DA-89975 بتاريخ 30/05/2026 لمركبة المؤمَّن له: تكلفة الإصلاح 3,500 ريال.
موقَّع من المقيّم.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 29 مايو 2026 (عبر التطبيق).
نموذج المطالبة مؤرخ في 8 يونيو 2026.
تقرير الحادث: تم الاستلام.
استمارة المركبة: تم الاستلام.
صورة رخصة القيادة: تم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.

=== Objection to the accident report ===
Final decision of 5 June 2026 on the objection to report NJ-19149645: fault share of the insured's side 75%.

=== Policy schedule ===
Policy OMI-3918779, comprehensive (COMP), in force from 2026-04-14 to 2027-04-13.
Insured: Abdullah.
Named on this policy as driver(s): Turki and Faisal.
Hyundai Accent 2019, plate ARE 6096. Sum insured SR 93,000. Deductible SR 1,000.
Kia K5 2023, plate KDL 5676. Sum insured SR 95,000. Deductible SR 1,000.
GMC Yukon 2020, plate EVK 1690. Sum insured SR 83,000. Deductible SR 1,000.

=== مراسلات أخرى ===
ملاحظة مكالمة: سأل العميل عن مدة اتخاذ القرار، وطُلب منه انتظار القرار.

=== Damage assessment ===
Damage assessment DA-38336, dated 9 June 2026. Repair cost of the insured's vehicle: SAR 3,000.
This assessment replaces DA-89975.
Signed by the assessor.

=== سجل رخصة القيادة ===
حامل الرخصة: فيصل، تاريخ الميلاد 2 مايو 1989، تاريخ انتهاء الرخصة 9 أبريل 2026.
جُدّدت الرخصة في 27 يوليو 2026.

=== مراسلات أخرى ===
إيصال سحب: نُقلت المركبة إلى ساحة الورشة، ودفع العميل الأجرة نقدًا.

=== Other correspondence ===
Email from the broker: my client has been loyal for 6 years and expects approval in full. I trust there will be no deductions.

=== Policy endorsement ===
Endorsement E-665. Effective date: 15/1/1448 AH. Issued on 2026-06-20.
Reporting window endorsement: claims may be reported within 30 days of the accident.
This endorsement is for the whole policy.

=== Policy endorsement ===
Endorsement E-915, issued 2026-05-13, effective 2026-05-13.
Reporting window endorsement: claims may be reported within 25 days of the accident.
This endorsement is for the whole policy.

=== Earlier claims on this policy ===
Claim CLM-32618, accident on 2026-02-13, vehicle KDL 5676, own damage. Status: paid. Amount: SR 2,050 paid.
Claim CLM-57849, accident on 2026-04-14, vehicle KDL 5676, own damage. Status: paid. Amount: SR 12,650 paid.
CLM-35420: own damage, vehicle KDL 5676, accident 2026-05-14, status open, SR 14,700 reserved.
CLM-59796: own damage, vehicle KDL 5676, accident 2026-05-15, status paid, SR 11,100 paid.

=== Other correspondence ===
Renewal offer: renew early and get roadside assistance free. This offer does not change the current policy.
```

My answer:

## dev-L9-0008

```text
=== Customer message ===
Please decide the claim for the damage to my own car under policy OMI-5156179 and tell me what you will pay.
I have already sent all the documents you need.

=== مراسلات أخرى ===
رسالة من الورشة: يمكن بدء العمل فور موافقة الشركة. الصدام الأمامي متوفر، والمصباح يحتاج إلى طلب.

=== Other correspondence ===
Renewal offer: renew early and get roadside assistance free. This offer does not change the current policy.

=== Damage assessment ===
Supplement DA-95557 of 2026-04-19 to assessment DA-70011: further hidden damage to the insured's vehicle, SR 350.
Signed by the assessor.

=== Damage assessment ===
Supplement DA-87608 of 2026-04-13 to assessment DA-55513: further hidden damage to the insured's vehicle, SR 500.
Signed by the assessor.

=== Driving licence record ===
Licence holder: Omar, born 31 January 1973. Licence expiry: 26 November 2027.

=== المطالبات السابقة على الوثيقة ===
CLM-97505: أضرار ذاتية، المركبة GVS 4692، تاريخ الحادث 4 يونيو 2025، الحالة مسحوبة، طُلب 7,500 ريال.
CLM-14614: أضرار ذاتية، المركبة GVS 4692، تاريخ الحادث 14 سبتمبر 2025، الحالة مدفوعة، دُفع 6,700 ريال.
CLM-47272: أضرار ذاتية، المركبة GVS 4692، تاريخ الحادث 7 ديسمبر 2025، الحالة مرفوضة، طُلب 16,150 ريال.
CLM-67634: أضرار ذاتية، المركبة GVS 4692، تاريخ الحادث 25 مارس 2026، الحالة مدفوعة، دُفع 4,150 ريال.

=== مراسلات أخرى ===
إيصال سحب: نُقلت المركبة إلى ساحة الورشة، ودفع العميل الأجرة نقدًا.

=== ملحق الوثيقة ===
الملحق E-635، صدر في 1 مارس 2026، ويسري من 29/9/1447هـ.
ملحق مبلغ التحمل: أصبح مبلغ التحمل 1,500 ريال.
يسري على الوثيقة كاملة.

=== جدول الوثيقة ===
الوثيقة OMI-5156179، تأمين شامل (COMP)، سارية من 2 نوفمبر 2025 إلى 1 نوفمبر 2026.
المؤمَّن له: عمر.
السائقون المسمَّون: دانة.
المركبة GVS 4692 (GMC Yukon 2020): مبلغ التأمين 31,000 ريال، ومبلغ التحمل 1,000 ريال.

=== Other correspondence ===
Quote from Al-Rimal Garage: full repair of the damage for SAR 2,650, parts included. Valid for 14 days.

=== Claim and document log ===
First notice of this claim logged on 10 April 2026 (by the claim form).
Claim form dated 10 April 2026.
Document log, Accident report: received.
Vehicle registration: received.
Driving licence copy: received.
Damage photos: received.
Damage assessment report: received.

=== تقييم الأضرار ===
التقييم DA-70011 بتاريخ 2026-04-16 لمركبة المؤمَّن له: تكلفة الإصلاح 750 ريال.
يحل هذا التقييم محل DA-55513.
موقَّع من المقيّم.

=== تقرير الحادث ===
التقرير NJ-43292180 الصادر عن نجم. تاريخ الحادث: 4 أبريل 2026.
مركبة المؤمَّن له في هذا الحادث: لوحة GVS 4692.
سائق هذه المركبة: عمر (المؤمَّن له).
الطرف الآخر: معروف وغير مؤمَّن عليه.
نسبة خطأ جانب المؤمَّن له: 25%.

=== تقييم الأضرار ===
التقييم DA-55513 بتاريخ 6 أبريل 2026 لمركبة المؤمَّن له: تكلفة الإصلاح 1,950 ريال.
موقَّع من المقيّم.

=== Other correspondence ===
Email from the broker: my client has been loyal for 9 years and expects approval in full. I trust there will be no deductions.

=== تقييم الأضرار ===
التقييم DA-61443 بتاريخ 23 أبريل 2026 لمركبة المؤمَّن له: تكلفة الإصلاح 2,550 ريال.
مسودة غير موقَّعة من المقيّم.

=== اعتراض على تقرير الحادث ===
اعتراض على التقرير NJ-43292180 قُدّم في 11 أبريل 2026 بطلب 0% لجانب المؤمَّن له، ولم يُبتّ فيه بعد.

=== Other correspondence ===
Call note: the customer asked how long a decision takes and was told to wait for the decision.
```

My answer:

## dev-L9-0009

```text
=== Customer message ===
I am writing about the damage to my own car, policy OMI-3792006. How much will be paid?
I was at the wheel when it happened.
All the required documents are with you.

=== ملحق الوثيقة ===
الملحق E-551، صدر في 10 فبراير 2026، ويسري من 14/02/2026.
ملحق السائق الشاب: مبلغ التحمل 4,000 ريال إذا كان عمر السائق أقل من 25 سنة.
يسري على الوثيقة كاملة.
أُلغي الملحق E-551 اعتبارًا من 21/02/2026.

=== المطالبات السابقة على الوثيقة ===
CLM-12456: أضرار ذاتية، المركبة HRT 9406، تاريخ الحادث 2025-09-24، الحالة مدفوعة، دُفع 7,550 ريال.
CLM-52976: أضرار ذاتية، المركبة HRT 9406، تاريخ الحادث 2025-10-13، الحالة مدفوعة، دُفع 13,150 ريال.

=== Other correspondence ===
Quote from Al-Rimal Garage: full repair of the damage for SR 25,300, parts included. Valid for 14 days.

=== Claim and document log ===
The claim was first notified on 2026-03-23, by the mobile app.
The claim form carries the date 2026-03-28.
Accident report: received.
Vehicle registration: received.
Document log, Driving licence copy: received.
Damage photos: missing.
Damage assessment report: received.

=== Policy schedule ===
Comprehensive (COMP) policy no. OMI-3792006. Period of cover: 12 July 2025 to 11 July 2026.
The insured is Majed.
Named on this policy as driver(s): Lama.
Vehicle HRT 9406 (Toyota Land Cruiser 2018): sum insured SAR 147,000, deductible SAR 500.

=== ملحق الوثيقة ===
الملحق E-887، صدر في 25/01/2026، ويسري من 6 فبراير 2026.
ملحق السائق الشاب: مبلغ التحمل 3,000 ريال إذا كان عمر السائق أقل من 25 سنة.
يسري على الوثيقة كاملة.

=== Other correspondence ===
Towing receipt: the vehicle was taken to the garage yard. The towing company was paid in cash by the customer.

=== تقييم الأضرار ===
التقييم DA-65320 بتاريخ 10 مارس 2026 لمركبة المؤمَّن له: تكلفة الإصلاح 29,450 ريال.
موقَّع من المقيّم.

=== مراسلات أخرى ===
ملاحظة مكالمة: سأل العميل عن مدة اتخاذ القرار، وطُلب منه انتظار القرار.

=== Driving licence record ===
Driving licence of Bandar. Date of birth 5 Jan 2006. Expiry date 2027-12-24.

=== Accident report ===
Najm, report no. NJ-71777933. The accident happened on 5 Mar 2026.
Vehicle of the insured in this accident: plate HRT 9406.
Driver of this vehicle: Bandar (a relative of the insured).
The other party was identified and has insurance.
Fault share of the insured's vehicle: 0%.

=== تقييم الأضرار ===
الملحق التكميلي DA-87351 بتاريخ 2026-03-14 للتقييم DA-65320: أضرار مخفية إضافية في مركبة المؤمَّن له بمبلغ 5,550 ريال.
موقَّع من المقيّم.
```

My answer:

## dev-L9-0010

```text
=== Customer message ===
Please decide the claim for the damage to my own car under policy OMI-2747780 and tell me what you will pay.
I was travelling abroad, which is why I reported late.
All the required documents are with you.

=== جدول الوثيقة ===
الوثيقة OMI-2747780، تأمين شامل (COMP)، سارية من 22/05/2025 إلى 21/05/2026.
المؤمَّن له: سارة.
السائقون المسمَّون: تركي.
المركبة NZU 7612 (Lexus ES 2022): مبلغ التأمين 162,000 ريال، ومبلغ التحمل 1,500 ريال.

=== Accident report ===
Traffic Police, report no. TP-25692295. The accident happened on 7 April 2026.
Vehicle of the insured in this accident: plate NZU 7612.
This vehicle was driven by Dana (a relative of the insured).
Other party: identified, no insurance.
The insured's side is 25% at fault.

=== Damage assessment ===
Supplementary assessment DA-51234, dated 17 April 2026, supplements DA-69269. Extra repair cost of the insured's vehicle: SAR 950.
Signed by the assessor.

=== Other correspondence ===
Note from the garage: work can start as soon as the insurer agrees. The front bumper is in stock, the headlight must be ordered.

=== سجل المطالبة والمستندات ===
سُجّل أول بلاغ عن هذه المطالبة في 12 مايو 2026 (عبر نموذج المطالبة).
نموذج المطالبة مؤرخ في 12 مايو 2026.
تقرير الحادث: تم الاستلام.
استمارة المركبة: تم الاستلام.
صورة رخصة القيادة: تم الاستلام.
صور الأضرار: تم الاستلام.
تقرير تقييم الأضرار: تم الاستلام.
إثبات سبب تأخر الإبلاغ: مستلم.

=== Other correspondence ===
Towing receipt: the vehicle was taken to the garage yard. The towing company was paid in cash by the customer.

=== ملحق الوثيقة ===
الملحق E-578، صدر في 17/03/2026، ويسري من 30/03/2026.
ملحق مبلغ التأمين: أصبح مبلغ التأمين 112,000 ريال.
يخص المركبة NZU 7612 فقط.

=== سجل رخصة القيادة ===
حامل الرخصة: دانة، تاريخ الميلاد 11 فبراير 2004، تاريخ انتهاء الرخصة 5 يناير 2028.

=== Damage assessment ===
Assessment DA-69269 of 9 Apr 2026 for the insured's vehicle: repair cost 1,850 SAR.
The assessor has signed this report.

=== مراسلات أخرى ===
ملاحظة مكالمة: سأل العميل عن مدة اتخاذ القرار، وطُلب منه انتظار القرار.

=== Damage assessment ===
Damage assessment DA-66646, dated 24 April 2026. Repair cost of the insured's vehicle: SAR 2,400.
The assessor has not signed this report.

=== Policy endorsement ===
Endorsement E-319, issued 2026-03-19, effective 19/10/1447 AH.
Reporting window endorsement: claims may be reported within 25 days of the accident.
This endorsement is for the whole policy.

=== تقييم الأضرار ===
التقييم DA-68829 بتاريخ 20/04/2026 لمركبة المؤمَّن له: تكلفة الإصلاح 1,950 ريال.
يحل هذا التقييم محل DA-69269.
موقَّع من المقيّم.

=== Policy endorsement ===
Endorsement E-858, issued 5 May 2026, effective 28/11/1447 AH.
Young driver endorsement. Deductible for drivers under 25: SR 2,500.
Applies to the whole policy.
Cancellation: endorsement E-858 ends on 2026-06-21, the cancellation date.

=== Policy endorsement ===
Endorsement E-150. Effective date: 11 April 2026. Issued on 30 March 2026.
Named drivers only endorsement. No one but the insured and the named drivers is authorised.
Applies to the whole policy.

=== المطالبات السابقة على الوثيقة ===
CLM-37368: أضرار ذاتية، المركبة NZU 7612، تاريخ الحادث 6 أغسطس 2024، الحالة مرفوضة، طُلب 22,000 ريال.
CLM-98623: أضرار ذاتية، المركبة NZU 7612، تاريخ الحادث 24/11/2024، الحالة مدفوعة، دُفع 14,300 ريال.
CLM-96197: مطالبة طرف ثالث، المركبة NZU 7612، تاريخ الحادث 6 أكتوبر 2025، الحالة مسحوبة، طُلب 14,050 ريال.
CLM-94428: أضرار ذاتية، المركبة NZU 7612، تاريخ الحادث 9 نوفمبر 2025، الحالة مدفوعة، دُفع 14,850 ريال.

=== Other correspondence ===
Quote from Al-Rimal Garage: full repair of the damage for SR 2,150, parts included. Valid for 14 days.
```

My answer:
