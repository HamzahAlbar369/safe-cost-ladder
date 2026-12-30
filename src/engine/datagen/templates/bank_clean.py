"""Unambiguous replacements for v1 phrases that hid who did what (DECISIONS D6.1). FICTIONAL.

Same keys, placeholders and index meaning as bank_en.py / bank_ar.py. Every line about a licence or a violation
now names its subject: the policyholder, who is the driver in every ticket that uses these keys.
"""

from __future__ import annotations

EN: dict[str, list[str]] = {
    "event_tp": [
        "On {acc} I hit another car in {city}. The other driver, {name}, is claiming against my policy.",
        "On {acc} I was involved in an accident in {city} and the other party, {name}, has filed a claim against me.",
        "{acc} in {city} I hit a car that belongs to {name}, and {name} wants your company to pay for it",
    ],
    "damage_tp": [
        "The damage assessment report for the other car comes to {amt}.",
        "The other car's damage has been assessed at {amt} in the assessment report.",
        "the other car got assessed at {amt}",
    ],
    "licence_none": [
        "I was driving, and I do not have a driving licence.",
        "I was at the wheel and have never been issued a driving licence.",
        "i was driving and i dont have a licence at all",
    ],
    "licence_wrong_class": [
        "I was driving, and my licence only covers motorcycles, not cars.",
        "I was at the wheel and my licence is for a different vehicle class.",
        "i was driving, my licence is for a different class of vehicle",
    ],
    "licence_forfeited": [
        "I was driving, and my licence had been suspended before the accident.",
        "I was at the wheel although my licence was withdrawn at the time.",
        "i was driving, my licence was suspended then",
    ],
    "licence_expired_renewed": [
        "I was driving; my licence had expired on {lexp} and I renewed it on {renew}.",
        "I was at the wheel. My licence had expired ({lexp}); it was renewed on {renew}.",
        "i was driving, my licence expired {lexp}, renewed {renew}",
    ],
    "licence_expired_not_renewed": [
        "I was driving; my licence expired on {lexp} and has not been renewed.",
        "I was at the wheel. My licence had expired on {lexp} and is still not renewed.",
        "i was driving, my licence expired {lexp}, not renewed yet",
    ],
    "v_fled_scene": [
        "I left the scene before the report was made.",
        "After the collision I drove away before {src} arrived.",
        "i left before {src} came",
    ],
    "v_intoxication": [
        "The report notes that I was driving under the influence of alcohol.",
        "I was driving and tested positive for drugs after the accident.",
        "report says i was drunk when i was driving",
    ],
    "v_racing_or_drifting": [
        "The report says I was drifting my car at the time.",
        "I was racing another car when it happened.",
        "i was drifting (tafheet)",
    ],
    "v_deliberate": [
        "The investigation found that I caused the collision on purpose.",
        "The report concludes that I crashed deliberately.",
        "they say i did it on purpose",
    ],
    "v_misrepresentation": [
        "It turned out that the damage figures I gave in my first submission were falsified.",
        "You found false information that I had put in my original claim form.",
        "some info i put in the claim was fake",
    ],
    "v_red_light_caused": [
        "The report says I crossed a red light and that this caused the accident.",
        "According to the report, I ran the red light and that is what caused the collision.",
        "report says i ran a red light and that caused it",
    ],
    "v_wrong_direction_caused": [
        "The report says I was driving against traffic and that this caused the accident.",
        "According to the report, I drove the wrong way and that caused the collision.",
        "report says i was driving the wrong way and that caused it",
    ],
    "v_racing_or_drifting_caused": [
        "The report says I was drifting and that this caused the crash.",
        "According to the report, my drifting caused the accident.",
        "report says i was drifting and that caused it",
    ],
}

MSA: dict[str, list[str]] = {
    "licence_none": [
        "كنت أقود السيارة بنفسي ولا أحمل رخصة قيادة.",
        "كنت أنا السائق ولم تصدر لي رخصة قيادة أصلًا.",
        "كنت أقود وليس لدي رخصة",
    ],
    "licence_wrong_class": [
        "كنت أقود السيارة بنفسي ورخصتي خاصة بالدراجات النارية وليست للسيارات.",
        "كنت أنا السائق ورخصتي لفئة مركبات مختلفة.",
        "كنت أقود ورخصتي لفئة مركبات أخرى",
    ],
    "licence_forfeited": [
        "كنت أقود السيارة بنفسي وكانت رخصتي موقوفة قبل الحادث.",
        "كنت أنا السائق وكانت رخصتي مسحوبة وقت الحادث.",
        "كنت أقود ورخصتي موقوفة وقتها",
    ],
    "licence_expired_renewed": [
        "كنت أقود السيارة بنفسي، وقد انتهت رخصتي في {lexp} وجدّدتها في {renew}.",
        "كنت أنا السائق، وكانت رخصتي منتهية ({lexp})، وجُدّدت بتاريخ {renew}.",
        "كنت أقود، رخصتي انتهت {lexp} وتجددت {renew}",
    ],
    "licence_expired_not_renewed": [
        "كنت أقود السيارة بنفسي، وقد انتهت رخصتي في {lexp} ولم أجدّدها.",
        "كنت أنا السائق، ورخصتي منتهية منذ {lexp} وما زالت غير مجددة.",
        "كنت أقود، رخصتي منتهية {lexp} ولم تتجدد",
    ],
    "v_fled_scene": [
        "غادرتُ موقع الحادث قبل إعداد التقرير.",
        "بعد الحادث انصرفتُ بسيارتي قبل وصول {src}.",
        "أنا غادرت المكان قبل وصول {src}",
    ],
    "v_intoxication": [
        "يذكر التقرير أنني كنت أقود تحت تأثير الكحول.",
        "ثبت بعد الحادث أنني كنت أقود تحت تأثير المخدرات.",
        "التقرير يقول إنني كنت أقود وأنا سكران",
    ],
    "v_racing_or_drifting": [
        "يذكر التقرير أنني كنت أفحّط بسيارتي وقت الحادث.",
        "كنت أتسابق بسيارتي مع سيارة أخرى عند وقوع الحادث.",
        "أنا كنت أفحط",
    ],
    "v_deliberate": [
        "انتهى التحقيق إلى أنني تعمّدت التصادم.",
        "خلص التقرير إلى أنني تسببت في الحادث عمدًا.",
        "يقولون إنني تعمدت الحادث",
    ],
    "v_misrepresentation": [
        "تبيّن أن أرقام الأضرار التي قدّمتُها في طلبي الأول كانت مزوّرة.",
        "وُجدت معلومات غير صحيحة كتبتُها أنا في نموذج مطالبتي الأصلي.",
        "كتبت في مطالبتي معلومات غير صحيحة عمدًا",
    ],
    "v_red_light_caused": [
        "يذكر التقرير أنني قطعت الإشارة الحمراء وأن ذلك سبب الحادث.",
        "بحسب التقرير، قطعتُ الإشارة الحمراء وكان ذلك سبب التصادم.",
        "التقرير يقول إنني قطعت الإشارة وهذا هو السبب",
    ],
    "v_wrong_direction_caused": [
        "يذكر التقرير أنني كنت أسير عكس الاتجاه وأن ذلك سبب الحادث.",
        "بحسب التقرير، قدتُ عكس السير وكان ذلك سبب التصادم.",
        "التقرير يقول إنني سرت عكس السير وهذا هو السبب",
    ],
    "v_racing_or_drifting_caused": [
        "يذكر التقرير أنني كنت أفحّط وأن ذلك سبب الحادث.",
        "بحسب التقرير، كنت أفحّط وكان ذلك سبب الحادث.",
        "التقرير يقول إنني كنت أفحط وهذا هو السبب",
    ],
}

SAUDI: dict[str, list[str]] = {
    "licence_none": [
        "أنا اللي كنت أسوق وما عندي رخصة.",
        "كنت أنا السواق وما طلعت رخصة أبد.",
        "أنا كنت أسوق ومافي عندي رخصة",
    ],
    "licence_wrong_class": [
        "أنا اللي كنت أسوق ورخصتي للدبابات بس مو للسيارات.",
        "كنت أنا السواق ورخصتي لفئة ثانية غير السيارة.",
        "أنا كنت أسوق ورخصتي فئة ثانية",
    ],
    "licence_forfeited": [
        "أنا اللي كنت أسوق ورخصتي كانت موقوفة قبل الحادث.",
        "كنت أنا السواق ورخصتي كانت مسحوبة وقتها.",
        "أنا كنت أسوق ورخصتي موقوفة وقتها",
    ],
    "licence_expired_renewed": [
        "أنا اللي كنت أسوق، رخصتي انتهت {lexp} وجددتها {renew}.",
        "كنت أنا السواق، ورخصتي كانت منتهية ({lexp}) وتجددت {renew}.",
        "أنا كنت أسوق، رخصتي خلصت {lexp} وجددتها {renew}",
    ],
    "licence_expired_not_renewed": [
        "أنا اللي كنت أسوق، رخصتي انتهت {lexp} وللحين ما تجددت.",
        "كنت أنا السواق، ورخصتي منتهية من {lexp} وما جددتها.",
        "أنا كنت أسوق، رخصتي خلصت {lexp} وما جددتها",
    ],
    "v_fled_scene": [
        "أنا مشيت من مكان الحادث قبل يطلع التقرير.",
        "بعد الحادث أنا رحت بسيارتي قبل يوصل {src}.",
        "أنا مشيت قبل يجي {src}",
    ],
    "v_intoxication": [
        "التقرير مكتوب فيه إني كنت أسوق وأنا سكران.",
        "طلع إني كنت أسوق وأنا متعاطي وقت الحادث.",
        "كنت أسوق وأنا سكران",
    ],
    "v_racing_or_drifting": [
        "التقرير يقول إني كنت أفحط بسيارتي.",
        "أنا كنت أتسابق مع سيارة ثانية.",
        "أنا كنت أفحط",
    ],
    "v_deliberate": [
        "التحقيق طلّع إني صدمت متعمد.",
        "التقرير يقول إني قاصد الحادث.",
        "يقولون إني متعمد الحادث",
    ],
    "v_misrepresentation": [
        "طلع إن أرقام الأضرار اللي قدمتها أنا في الطلب الأول مزورة.",
        "لقوا معلومات غلط متعمدة كتبتها أنا في نموذج المطالبة.",
        "أنا كتبت معلومات مزورة بالمطالبة",
    ],
    "v_red_light_caused": [
        "التقرير يقول إني قطعت الإشارة وهذا اللي سبب الحادث.",
        "حسب التقرير أنا قطعت الإشارة وهذا سبب الصدمة.",
        "أنا قطعت الإشارة وهذا هو السبب",
    ],
    "v_wrong_direction_caused": [
        "التقرير يقول إني كنت ماشي عكس السير وهذا سبب الحادث.",
        "حسب التقرير أنا مشيت عكس السير وهذا سبب الصدمة.",
        "أنا مشيت عكس السير وهذا هو السبب",
    ],
    "v_racing_or_drifting_caused": [
        "التقرير يقول إني كنت أفحط وهذا اللي سبب الحادث.",
        "حسب التقرير أنا كنت أفحط وهذا السبب.",
        "أنا كنت أفحط وهذا هو السبب",
    ],
}

CLEAN: dict[str, dict[str, list[str]]] = {"en": EN, "msa": MSA, "saudi": SAUDI}
