def totalcalc(billamount,tippercentage):
    total=billamount*(1+0.1*tippercentage)
    total=round(total,2)
    print(f"Please pay ${total}")

totalcalc(185,18.265)
