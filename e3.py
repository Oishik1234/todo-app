import shutil #shell utilities ### we will use this to cresate a zip file

shutil.make_archive("output","zip","files/subfiles/")

import zipfile ### better way to create a zipfile than shutil
