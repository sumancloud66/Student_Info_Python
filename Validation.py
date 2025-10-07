#File Name & Modulke Name
from StudentExcept import *
def name_validation(name):
    if(len(name)==0):
        raise ZeroLengthError
    else:
        words = name.split()
        if(len(words)==0):
            raise SpaceError
        else:
            res=True
            for word in words:
                if(not word.isalpha()):
                    res=False
                    break
            if(res):
                return name
            else:
                raise InvalidNameError