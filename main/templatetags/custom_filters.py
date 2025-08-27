
import jdatetime
from django import template
months = [
    'حمل',
    'ثور',
    'جوزا',
    'سرطان',
    'اسد',
    'سنبله',
    'میزان',
    'عقرب',
    'قوس',
    'جدی',
    'دلو',
    'حوت',
]
register = template.Library()
@register.filter
def shamsi_date(date,type):
    try:
        if type == "g":
            return date
        converted_date = list(map(int, date.split("-")))
        shamsi = list(jdatetime.GregorianToJalali(*converted_date).getJalaliList())  
        if type == "o":
            return f"{shamsi[0]}-{shamsi[1]}-{shamsi[2]}"

        shamsi[1] = months[shamsi[1]-1]
        return f"{shamsi[1]}-{shamsi[2]}-{shamsi[0]}"
    except:
        return date
    

@register.filter
def return_logs(log,language):
    if language == "en":
        return log.en
    if language == "ps":
        return log.ps
    if language == "fa":
        return log.fa
    if language == "ar":
        return log.ar
