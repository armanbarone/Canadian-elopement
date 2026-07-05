import math
from data import *

def ceil_to(n, step):
    return math.ceil(n / step) * step

def compute_province(name):
    p = PROVINCES[name]
    out = {}
    for t in ("T1", "T2", "T3"):
        nights = NIGHTS[t]
        days = DAYS[t]
        accom = p["nightly_rate"] * nights
        activity = p["activity_t1"] if t == "T1" else (p["activity_t2"] if t == "T2" else p["activity_t3"])
        officiant = p["officiant"][t]
        hm = p["hm"][t]
        florals = p["florals"][t]
        attire = ATTIRE_TOTAL[t]
        dining = p["dining_t1"] if t == "T1" else p["daily_dining"] * days
        transport = 0 if t == "T1" else p["daily_transport"] * days
        insurance = INSURANCE[t]
        permits = p["permits"][t]
        album = ALBUM[t]
        subtotal_before_misc = (accom + activity + officiant + hm + florals + attire +
                                 dining + transport + insurance + permits + album)
        misc = round(subtotal_before_misc * 0.05)
        cogs = subtotal_before_misc + misc

        fee = FEE_TOTAL[t]
        all_in = cogs * (1 + MARKUP) + fee
        list_price = ceil_to(all_in, ROUND_TO)

        flight = p["flight_rt"]
        his_accom = p["his_nightly"] * nights if t != "T1" else p["his_nightly"] * 1
        his_meals = p["his_daily_meal"] * days
        arman_personal = flight + his_accom + his_meals

        gross = list_price - cogs
        net = gross - arman_personal
        gross_pct = gross / list_price
        net_pct = net / list_price
        photovideo = FEE["Photography coverage"][t] + FEE["Videography / cinematic film"][t]
        photovideo_pct = photovideo / list_price

        out[t] = dict(nights=nights, days=days, accom=accom, activity=activity, officiant=officiant,
                      hm=hm, florals=florals, attire=attire, dining=dining, transport=transport,
                      insurance=insurance, permits=permits, misc=misc, album=album, cogs=cogs,
                      fee=fee, all_in=all_in, list_price=list_price, flight=flight,
                      his_accom=his_accom, his_meals=his_meals, arman_personal=arman_personal,
                      gross=gross, net=net, gross_pct=gross_pct, net_pct=net_pct,
                      photovideo=photovideo, photovideo_pct=photovideo_pct)
    return out

if __name__ == "__main__":
    for name in PROVINCE_ORDER:
        r = compute_province(name)
        print(f"\n=== {name} ===")
        for t in ("T1", "T2", "T3"):
            d = r[t]
            print(f"  {t}: COGS={d['cogs']:.0f} Fee={d['fee']} AllIn={d['all_in']:.0f} "
                  f"ListPrice={d['list_price']} Gross={d['gross']:.0f} ArmanPersonal={d['arman_personal']:.0f} "
                  f"Net={d['net']:.0f} GrossPct={d['gross_pct']:.1%} NetPct={d['net_pct']:.1%} PhotoVideoPct={d['photovideo_pct']:.1%}")
