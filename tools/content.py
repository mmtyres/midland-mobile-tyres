"""
Reviews and service-page wording for the Midland Mobile Tyres site.

After changing anything here, run:  python3 tools/build_site.py
"""

# ============================ REVIEWS =============================
# Real Google reviews, copied word for word. Only ever add genuine ones.
# To add one: copy a line, paste it at the top, change name / date / text.
# Update REVIEW_COUNT, REVIEW_RATING and REVIEWS_CHECKED at the same time.
REVIEW_RATING = "5.0"
REVIEW_COUNT = 6
REVIEWS_CHECKED = "December 2026"

REVIEWS = [
    ("Nehman M.", "December 2026", "Excellent service. I was stranded with a puncture in the early hours of the morning, midland mobile tyres answered the phone immediately and came and replaced my tyre within 45 minutes. Thank you so much for your service, kindness and efficiency."),
    ("Mihai R.", "December 2026", "Really happy with the service! He came to my house and changed both my front tyres while I got on with my day. I didn’t have to do a thing. Such a convenient service. Would definitely recommend him!"),
    ("Vicki B.", "December 2026", "Fantastic service from start to finish! Fast, reliable and extremely professional. The customer service was brilliant, and the whole process was quick and hassle-free. They arrived promptly, got the job done efficiently and were genuinely helpful throughout. Would highly recommend to anyone needing mobile tyre services. Excellent service all round! 🚗"),
    ("Howard C.", "December 2026", "Great price, speedy service! Would highly recommend."),
    ("J Dean", "December 2026", "Great service fast and reliable thank you 👍🏻"),
    ("Lu", "December 2026", "Great service would highly recommend!"),
]

# ========================= SERVICE PAGES ==========================
# "service" must match the name used in SERVICES in build_site.py.
# "review" is the position in REVIEWS above (0 = first), or None.
SERVICE_PAGES = [
    {
        "service": "Tyre Changes",
        "slug": "mobile-tyre-replacement",
        "name": "Mobile Tyre Replacement",
        "title": "Mobile Tyre Replacement Telford & Shropshire | 24/7",
        "desc": "New tyres fitted at your home, work or roadside in Telford and across Shropshire, 24/7. Tell us your tyre size and we come to you.",
        "lead": "New tyres fitted on your driveway, at work or at the roadside, 24 hours a day. You don't need to visit a garage.",
        "review": 1,
        "sections": [
            ("New Tyres, Fitted Where You're Parked", [
                "Give us your tyre size and location, and we'll go through the tyres we can get for you and the price before we set off. Then we come to you, take the old tyre off and fit the new one.",
                "It suits anyone who can't spare a morning at a tyre centre, and anyone whose tyre isn't safe to drive on.",
            ]),
            ("When Should a Tyre Be Replaced?", [
                "In the UK, car tyres must have at least 1.6mm of tread across the central three-quarters of the width, all the way round. Below that you can be fined up to £2,500 and given three penalty points for each illegal tyre.",
                "Don't wait for the legal limit if you notice any of these:",
            ]),
        ],
        "points": [
            ("Low tread", "Hold a 20p coin in the main grooves. If you can see its outer band, get the tyre checked."),
            ("Bulges or cuts in the sidewall", "These can mean the tyre's structure is damaged, and they can't be repaired."),
            ("Cracks in the rubber", "Older tyres can perish even when they have plenty of tread left."),
            ("Uneven wear", "Wear on one edge often points to a pressure or alignment problem."),
        ],
        "faq": [
            ("How do I find my tyre size?", "Look on the side of the tyre for a number like 205/55 R16. If you're not sure, send us a photo of it on WhatsApp."),
            ("Do I need to be there while the tyre is fitted?", "We need the car keys and room to work around the car. Call us to arrange it if you'll be at work or busy indoors."),
            ("Can I replace just one tyre?", "Usually, yes. It's best for the two tyres on the same axle to match and have similar tread, so we'll tell you if replacing the pair makes more sense."),
        ],
    },
    {
        "service": "Puncture Repairs",
        "slug": "puncture-repair",
        "name": "Mobile Puncture Repair",
        "title": "Mobile Puncture Repair Telford & Shropshire | 24/7",
        "desc": "Puncture? We come to your home, work or roadside in Telford and Shropshire, 24/7. Repaired if it's safe, replaced if it isn't.",
        "lead": "Nail, screw or slow puncture? We come to you, repair it if it's safe to repair, and replace the tyre if it isn't.",
        "review": 0,
        "sections": [
            ("Puncture Repairs That Come to You", [
                "Driving on a flat can ruin a tyre that could have been repaired. If you have a puncture, park somewhere safe and call us, and we'll come to the car.",
                "If something is stuck in the tyre, leave it there. Pulling it out can let the air out quickly, and it helps us find the damage.",
            ]),
            ("Can My Tyre Be Repaired?", [
                "It depends where the damage is and how big it is. We'll look at the tyre and tell you honestly. As a general guide:",
            ]),
        ],
        "points": [
            ("Often repairable", "A small hole, up to about 6mm, in the central three-quarters of the tread."),
            ("Not repairable: sidewall or shoulder", "Damage near the edge or on the side of the tyre means it needs replacing."),
            ("Not repairable: driven on flat", "Driving with no air can damage the inside of the tyre, even if it looks fine outside."),
            ("Not repairable: already worn out", "There's no point repairing a tyre that's at or near the legal tread limit."),
        ],
        "faq": [
            ("I have a slow puncture. Is it urgent?", "Get it looked at soon. A slow puncture can get worse without warning, and low pressure makes the car harder to control. Don't set off on a long journey with one."),
            ("Can you help if my car has no spare wheel?", "Yes. Many newer cars only have a repair kit. We come to you, so you don't need a spare."),
            ("I've used tyre foam or sealant. Can it still be repaired?", "Sometimes not, so tell us when you call. We'll let you know whether to expect a repair or a new tyre."),
        ],
    },
    {
        "service": "Locking Wheel Nut Removal",
        "slug": "locking-wheel-nut-removal",
        "name": "Locking Wheel Nut Removal",
        "title": "Locking Wheel Nut Removal Telford & Shropshire | 24/7",
        "desc": "Lost or broken locking wheel nut key? Mobile locking wheel nut removal in Telford and across Shropshire, 24/7. We come to you.",
        "lead": "Lost the key, or the nut is damaged and won't budge? We come to you and remove it, so your wheel can come off.",
        "review": 3,
        "sections": [
            ("Lost Your Locking Wheel Nut Key?", [
                "Locking wheel nuts stop thieves taking your wheels, but without the matching key you can't get the wheel off either. That often only comes to light when you have a puncture, or when a garage can't start work on the car.",
                "We come to your home, work or the roadside to remove them. If you also need a new tyre or a puncture repair, tell us and we can do it in the same visit.",
            ]),
            ("Before You Call, Check These Places", [
                "The key is a small metal socket, sometimes in a plastic pouch. It's worth a quick look in:",
            ]),
        ],
        "points": [
            ("The boot", "Under the floor, with the spare wheel, jack or repair kit."),
            ("The glovebox and door pockets", "It's often kept with the car's handbook."),
            ("Under the seats or in the centre console", "Garages sometimes leave it in the cabin after a service."),
            ("The last garage you used", "It may still be on their wheel gun, so give them a ring."),
        ],
        "faq": [
            ("What if the key is broken or the nut is rounded off?", "Call us and describe it, or send a photo on WhatsApp. We remove damaged nuts as well as ones with a missing key."),
            ("What goes back on the wheel afterwards?", "The removed nuts can't usually be used again, so you'll need replacements. Ask us about this when you call, so we know what your car takes."),
            ("Can you take them off all four wheels?", "Yes. If the key is lost for good, it makes sense to remove all four so you aren't stuck next time."),
        ],
    },
    {
        "service": "Battery Assistance",
        "slug": "battery-assistance",
        "name": "Mobile Battery Assistance",
        "title": "Flat Car Battery Help Telford & Shropshire | 24/7",
        "desc": "Flat car battery? We come to your home, work or roadside in Telford and Shropshire, 24/7, to get you started again.",
        "lead": "Car won't start? We come out day or night to get you going, and help you sort out a replacement if necessary.",
        "review": 5,
        "sections": [
            ("Flat Battery? We'll Come to You", [
                "Batteries tend to give up at the worst time: cold mornings, late nights, or after the car has been standing for a while. Call us and we'll come to you and get you started.",
                "If the battery won't hold its charge, we'll help you sort out a replacement.",
            ]),
            ("Is It the Battery?", [
                "These are common signs of a weak or flat battery:",
            ]),
        ],
        "points": [
            ("Clicking when you turn the key", "Or the engine turns over slowly and won't catch."),
            ("Dim lights", "Headlights or dashboard lights are weak, or fade as you try to start."),
            ("It keeps going flat", "Needing a jump start more than once suggests the battery or charging system needs attention."),
            ("It's a few years old", "Many car batteries last around five years, and lots of short trips can shorten that."),
        ],
        "faq": [
            ("Should I turn the engine off straight after a jump start?", "No. Keep it running and go for a decent drive so the battery can recharge. If it's flat again next time, it may need replacing."),
            ("Can you come to my house for a flat battery?", "Yes. We come to homes, workplaces and the roadside, 24 hours a day."),
            ("What should I tell you when I call?", "Your location, the make and model of the car, what happens when you try to start it, and whether it has stop-start, as those cars need a particular type of battery."),
        ],
    },
    {
        "service": "Roadside Assistance",
        "slug": "emergency-roadside-tyres",
        "name": "24/7 Emergency Roadside Tyre Help",
        "title": "Emergency Tyre Fitting Telford & Shropshire | 24/7",
        "desc": "Stranded with a flat tyre? 24/7 emergency mobile tyre fitting and roadside help in Telford and across Shropshire. Call now.",
        "lead": "Stranded with a flat or a blowout? Get somewhere safe and call us. We answer day and night.",
        "review": 0,
        "sections": [
            ("Emergency Tyre Help, Day or Night", [
                "We're available 24 hours a day, every day, including weekends and bank holidays. Tell us where you are and what's happened, and we'll give you an ETA.",
                "A WhatsApp location pin is the quickest way to help us find you, especially on country roads.",
            ]),
            ("What to Do If You Get a Flat Tyre", [
                "Your safety comes first. Slow down gently, avoid braking hard, and then:",
            ]),
        ],
        "points": [
            ("Pull over somewhere safe", "Stop away from traffic if you can, on firm, level ground, and switch your hazard lights on."),
            ("On a motorway or fast road", "Leave by the left-hand doors, get behind the barrier and well away from traffic. Never try to change a tyre there."),
            ("If you're in danger", "If you can't get to a safe place, stay in the car with your seatbelt on and call 999."),
            ("Call us", "Have your location, car and tyre size ready. If you can't find the size, we'll help."),
        ],
        "faq": [
            ("How quickly can you get to me?", "It depends where you are, traffic and how busy we are. We'll give you an honest ETA when you call."),
            ("Can you work on a motorway?", "Not always, as there are strict safety rules about working beside live traffic. Get to safety first, then call us with your exact location and we'll tell you the best option."),
            ("Can I drive slowly on a flat tyre to somewhere better?", "Only as far as you need to reach a safe place to stop. Driving on a flat can wreck the tyre and damage the wheel."),
        ],
    },
]
