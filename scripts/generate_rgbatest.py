from PIL import Image
import os
import numpy as np
import cv2

def test():

    cta1 = Image.open("inputimg/001mCTA1_z15.png")
    cta2 = Image.open("inputimg/001mCTA2_z15.png")
    cta3 = Image.open("inputimg/001mCTA3_z15.png")
    baseline = Image.open("inputimg/001mCTAbaseline_z15.png")
    result = Image.open("data/001.png")

    r, g, b,a = cta1.getpixel((10, 10))
    print(f'Pixel of cta1 (0,0): Red={r} Green={g} Blue={b} Alpha={a}')
    r, g, b,a = cta2.getpixel((10, 10))
    print(f'Pixel of cta2 (0,0): Red={r} Green={g} Blue={b} Alpha={a}')
    r, g, b,a = cta3.getpixel((10, 10))
    print(f'Pixel of cta3 (0,0): Red={r} Green={g} Blue={b} Alpha={a}')
    r, g, b,a = baseline.getpixel((10, 10))
    print(f'Pixel of baseline (0,0): Red={r} Green={g} Blue={b} Alpha={a}')
    r, g, b,a = result.getpixel((10, 10))
    print(f'Pixel of result (0,0): Red={r} Green={g} Blue={b} Alpha={a}')


def sum_RGBA():
    save_path = "data/"
    cta1_path = "ori_mCTA1/"
    cta2_path = "ori_mCTA2/"
    cta3_path = "ori_mCTA3/"
    baseline_path = "baseline/"
    cbf_ctp_path = "CBF_CTP/"
    cta1 = Image.open("inputimg/001mCTA1_z15.png").convert("L")
    cta2 = Image.open("inputimg/001mCTA2_z15.png").convert("L")
    cta3 = Image.open("inputimg/001mCTA3_z15.png").convert("L")
    baseline = Image.open("inputimg/001mCTAbaseline_z15.png").convert("L")
    four_channels_data = Image.merge("RGBA",(cta1,cta2,cta3,baseline))

    save_path = "data/001.png"
    four_channels_data.save(save_path)


if __name__ == "__main__":
    '''
    img = Image.open("inputimg/001mCTA1_z15.png")
    print(img)
    r, g, b,a = img.getpixel((10, 10))
    print(f'Pixel (0,0): Red={r} Green={g} Blue={b} Alpha={a}')'''
    sum_RGBA()
    #test()

