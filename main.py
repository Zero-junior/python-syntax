# ==========  O'zgaruvchi e'lon qilish tartibi     ===========
""""
Katta/ kichik harf sezuvchanligi (case-sensitive)

age va Age ikki xil o'zgaruvchi hisoblanadi.
"""
age = 15
Age = 20
print(age)  # 15
print(Age)  # 20


#==============   Code yozilishi   ================

"""
Har doim yangi qatorda kod yozish

Python-da qator oxiri {;} belgi  bilan tugatilmaydi (ixtiyoriy).
"""
# print("Hello") print("Bye Bye!")   #syntax error

print("Hello"); print("Bye Bye!") # muommosiz ishlaydi

#lekin {;} belgi bilan ishlatish va kodlarni bitta qatorda yozish 
# tavfsiya etilmedi. Bu kod tushunilishini murakkablashtiradi.
# Python esa soddalikni yoqtiradi


# ============    Comment     ==========

"""
Kommentariya qo'shish

Bir qator uchun: #

Ko'p qator uchun: ("""    """ yoki ''' ... ''')
"""

# Bu bir qatorli izoh
"""
Bu
ko'p qatorli
izoh
"""


#  ============   Output - ekranga chiqarish    ==========

'''
Output - bu dastur bajarilgandan so'ng foydalanuvchiga ko'rsatiladigan natija.
Python-da outputni chiqarish uchun print() funksiyasi ishlatiladi.

String - so'zlarni chiqarayotganda ('', yoki "") bittalik yoki ikkitalik
qo'shtirnoq ichiga malumot yoziladi.

Aks holda syntax error bo'ladi va dastur ishlamaydi.
'''

print("Hello world")



# =======  Sep()    ========

'''
sep() - bir nechta elementni ajratish uchun ishlatiladi
'''
print(1, 2, 3, sep="-")   #1-2-3


# ==========  End()     ==========

'''
end - qator oxirini belgilaydi (default: \n - yangi qator)
'''

print("Salom", end=" ")
print("Python")              # Salom Python

