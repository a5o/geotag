#!/usr/bin/env python3

# code partially taken from https://gist.github.com/c060604

import argparse
from PIL import Image
import piexif
import datetime
import re

def parse_arguments():
    parser = argparse.ArgumentParser(description='Template script')
    parser.add_argument('--img', type=str,nargs="+",required=True,help='Image file')
    parser.add_argument('--timedelta', type=int, required=True,help='Timedelta in hours')
    args = parser.parse_args()
    return args

if __name__ == "__main__":
    args = parse_arguments()
    # process image files
    for fname in args.img:
        im = Image.open(fname)
        exif_dict = piexif.load(im.info["exif"])
        dt = exif_dict['Exif'][36867]
        m = re.match('(....):(..):(..) (..):(..):(..)',str(dt,'utf-8'))
        h = int(m.group(4))
        h = str(h + args.timedelta)
        exif_dict['Exif'] = { 36867: datetime.datetime(int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)) + args.timedelta, int(m.group(5)), int(m.group(6))).strftime("%Y:%m:%d %H:%M:%S") }
        exif_bytes = piexif.dump(exif_dict)
        piexif.insert(exif_bytes, fname)
            
