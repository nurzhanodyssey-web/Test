# мелкие правки shots.py: список (старое, новое); что не нашлось — печатается
import sys
def patch(L,f='shots.py'):
    s=open(f).read()
    for a,b in L:
        if a in s: s=s.replace(a,b,1)
        else: print('НЕТ:',a[:90])
    open(f,'w').write(s)
