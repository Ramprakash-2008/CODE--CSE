n=int(input("enter the amount :\t"))
country=input("enter the country belongs to  :")
print("1-Indian \n 2-American \n 3-china \n 4- Germany \n 5-england \n 6- kuwaiti")
m=int(input("enter the country code to be converted :"))
if(m==1):
    if country.lower()=="indian" :
        print("the given amount is ",n)
    elif country.lower()=="american":
        ind=n*86.07
        print("the",n,"american dollar in indian  rupee is  ",ind)
    elif country.lower()=="germany":
        ind=n*99.5
        print("the",n," germany euro in indian rupee is  ",ind)
    elif country.lower()=="china":
        ind=n*12.00
        print("the",n," chinese yuan in indian rupee is  ",ind)
    elif country.lower()=="england":
        ind=n*117.05
        print("the",n," england pound in indian rupee is  ",ind)
    else:
        ind=n*281.15
        print("the",n," kuwaiti dinar in indian rupee is",ind)
if(m==2):
    if country.lower()=="american" :
        print("the given amount is ",n)
    elif country.lower()=="indian":
        ind=n*0.012
        print("the ",n,"indian rupee in american dollar is  ",ind)
    elif country.lower()=="germany":
        ind=n*1.16
        print("the",n," germany euro in american dollar is  ",ind)
    elif country.lower()=="china":
        ind=n*0.14
        print("the",n,"chinese yuan in american dollar is  ",ind)
    elif country.lower()=="england":
        ind=n*1.36
        print("the",n," england pound in american dollar is  ",ind)
    else:
        ind=n*3.27
        print("the ",n,"kuwaiti dinar in american dollar is",ind)
    if(m==3):
        if country.lower()=="china" :
         print("the given amount is ",n)
    elif country.lower()=="american":
        ind=n*7.17
        print("the",n," american dollar in chinese yuan  is  ",ind)
    elif country.lower()=="germany":
        ind=n*8.23
        print("the",n," germany euro in chinese yuan is  ",ind)
    elif country.lower()=="indian":
        ind=n*0.083
        print("the",n," indian rupee in chinese yuan is  ",ind)
    elif country.lower()=="england":
        ind=n*9.75
        print("the",n," england pound in chinese yuan is  ",ind)
    else:
        ind=n*23.43
        print("the",n,"kuwaiti dinar in chinese yuan is",ind)
    if(m==4):
        if country.lower()=="germany" :
        print("the given amount is ",n)
    elif country.lower()=="american":
        ind=n*0.87
        print("the",n," american dollar in germany euro is  ",ind)
    elif country.lower()=="indian":
        ind=n*0.010
        print("the",n," indian rupee in germany euro is  ",ind)
    elif country.lower()=="china":
        ind=n*0..12
        print("the",n," chinese yuan in germany euro is  ",ind)
    elif country.lower()=="england":
        ind=n*1.18
        print("the ",n,"england pound in germany euro is  ",ind)
    else:
        ind=n*2.83
        print("the ",n,"kuwaiti dinar in germany euro is",ind)
    if(m==5):
        if country.lower()=="england" :
        print("the given amount is ",n)
    elif country.lower()=="american":
        ind=n*0.74
        print("the ",n,"american dollar in england pound is  ",ind)
    elif country.lower()=="germany":
        ind=n*0.85
        print("the",n," germany euro in england  pound is  ",ind)
    elif country.lower()=="china":
        ind=n*0.10
        print("the",n," chinese yuan in england pound is  ",ind)
    elif country.lower()=="indian":
        ind=n*0.0086
        print("the ",n,"indian rupee in england pound is  ",ind)
    else:
        ind=n*2.41
        print("the ",n,"kuwaiti dinar in england pound is",ind)
    if(m==6):
        if country.lower()=="kuwaiti" :
        print("the given amount is ",n)
    elif country.lower()=="american":
        ind=n*0.31
        print("the",n," american dollar in kuwaiti dinar is  ",ind)
    elif country.lower()=="germany":
        ind=n*0.35
        print("the",n," germany euro in kuwaiti dinar is  ",ind)
    elif country.lower()=="china":
        ind=n*0.043
        print("the",n," chinese yuan in kuwaiti dinar is  ",ind)
    elif country.lower()=="england":
        ind=n*0.42
        print("the",n," england pound in kuwaiti dinar is  ",ind)
    else:
        ind=n*0.0036
        print("the",n," indian rupee in kuwaiti dinar is",ind)