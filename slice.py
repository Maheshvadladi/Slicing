Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#slicing
a="codegnan"
a[0]+a[1]+a[2]+a[3]
'code'
a[0:3]
'cod'
a[0:4]
'code'
a[:4]
'code'
a[4:]
'gnan'
\
>>> a = "Simple is better than complex"
>>> a[10:16]
'better'
>>> a[22:29]
'complex'
>>> a[0:6]
'Simple'
>>> b="Beautiful is better than ugly"
>>> b[0:9]
'Beautiful'
>>> b[13:19]
'better'
>>> b[25:29]
'ugly'
>>> a="work hard until you succeed"
>>> a[-24:-28]
''
>>> a[-27:-25]
'wo'
>>> a[-27:-23]
'work'
>>> a[-17:-12]
'until'
>>> a[-22:-18]
'hard'
>>> a[-11:-8]
'you'
>>> b="vijayawada is a royal city"
>>> b[-10:-5]
'royal'
>>> b[-26:-16]
'vijayawada'
>>> b[-4:0]
''
>>> b[-4:]
'city'
>>> a[-7:]
'succeed'
