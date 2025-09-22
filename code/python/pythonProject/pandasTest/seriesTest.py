import pandas as pd
import numpy as np

dicti = {1:"12","2":"2",2.3:"1"}
series_dict=pd.Series(dicti,index=["2",1])
s = pd.Series(np.array([1, 2, 3, 4]))
print(s)