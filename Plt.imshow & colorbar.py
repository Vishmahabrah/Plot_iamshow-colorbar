#!/usr/bin/env python
# coding: utf-8

# In[1]:


import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import numpy as np
import pandas as pd
import random


# In[2]:


img= mpimg.imread("/Users/pritamsaha/Downloads/pritam.jpg")
img


# In[3]:


type(img)


# In[4]:


img.shape


# In[5]:


img.ndim


# In[6]:


plt.figure(figsize=(13,7))
plt.imshow(img,cmap="Accent")
plt.axis("off")
plt.colorbar()
single_channel=img[:,:,1]
plt.imshow(single_channel,cmap="hot")
plt.imshow(img)




# **PART 13**

# In[7]:


import matplotlib.pyplot as plt
import matplotlib.image as mpimg


# In[8]:


img_2=mpimg.imread("/Users/pritamsaha/Downloads/ps.jpg")
img_2


# In[9]:


plt.figure(figsize=(6,8))
plt.axis("off")
plt.imshow(img_2)
plt.colorbar()
plt.show()


# In[10]:


RGB_color=img_2[:,:,2]
plt.figure(figsize=(16,9))
plt.axis("off")
plt.imshow(RGB_color,cmap="Blues")
plt.colorbar()
plt.show()
plt.savefig("myself.png")


# In[16]:


cmap = "Accent, Accent_r, Blues, Blues_r, BrBG, BrBG_r, BuGn, BuGn_r, BuPu, BuPu_r, CMRmap, CMRmap_r, Dark2, Dark2_r, GnBu, GnBu_r, Greens, Greens_r, Greys, Greys_r, OrRd, OrRd_r, Oranges, Oranges_r, PRGn, PRGn_r, Paired, Paired_r, Pastel1, Pastel1_r, Pastel2, Pastel2_r, PiYG, PiYG_r, PuBu, PuBuGn, PuBuGn_r, PuBu_r, PuOr, PuOr_r, PuRd, PuRd_r, Purples, Purples_r, RdBu, RdBu_r, RdGy, RdGy_r, RdPu, RdPu_r, RdYlBu, RdYlBu_r, RdYlGn, RdYlGn_r, Reds, Reds_r, Set1, Set1_r, Set2, Set2_r, Set3, Set3_r, Spectral, Spectral_r, Wistia, Wistia_r, YlGn, YlGnBu, YlGnBu_r, YlGn_r, YlOrBr, YlOrBr_r, YlOrRd, YlOrRd_r, afmhot, afmhot_r, autumn, autumn_r, binary, binary_r, bone, bone_r, brg, brg_r, bwr, bwr_r, cividis, cividis_r, cool, cool_r, coolwarm, coolwarm_r, copper, copper_r, cubehelix, cubehelix_r, flag, flag_r, gist_earth, gist_earth_r, gist_gray, gist_gray_r, gist_heat, gist_heat_r, gist_ncar, gist_ncar_r, gist_rainbow, gist_rainbow_r, gist_stern, gist_stern_r, gist_yarg, gist_yarg_r, gnuplot, gnuplot2, gnuplot2_r, gnuplot_r, gray, gray_r, hot, hot_r, hsv, hsv_r, inferno, inferno_r, jet, jet_r, magma, magma_r, nipy_spectral, nipy_spectral_r, ocean, ocean_r, pink, pink_r, plasma, plasma_r, prism, prism_r, rainbow, rainbow_r, seismic, seismic_r, spring, spring_r, summer, summer_r, tab10, tab10_r, tab20, tab20_r, tab20b, tab20b_r, tab20c, tab20c_r, terrain, terrain_r, twilight, twilight_r, twilight_shifted, twilight_shifted_r, viridis, viridis_r, winter, winter_r"
cmap_name_list = cmap.split(sep=", ")
cmap_name_list


# In[17]:


save_image_addr_name = []

for i in range(len(cmap_name_list)):
    xstr = cmap_name_list[i]
    save_image_addr_name.append("/Users/pritamsaha/Downloads/cmap_image/_" + "boys_" + xstr + ".png")
    print(save_image_addr_name[i])


# In[ ]:


import matplotlib.pyplot as plt
import numpy as np

save_image_addr_name = []

# Build save paths
for i in range(len(cmap_name_list)):
    save_path = "/Users/pritamsaha/Downloads/cmap_image/" + "boys_" + cmap_name_list[i] + ".png"
    save_image_addr_name.append(save_path)

# Apply each colormap
plt.figure(figsize=(12,8))

for i in range(len(cmap_name_list)):
    cmap_x = cmap_name_list[i]     
    save_path = save_image_addr_name[i]

    plt.axis("off")
    plt.imshow(img, cmap=cmap_x)   
    print(save_path)
    print(cmap_x)

    plt.savefig(save_path, dpi=300, bbox_inches="tight", facecolor="k")
    plt.show()


# In[ ]:




