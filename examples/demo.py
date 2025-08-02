import os
import cv2
from py_watermark import embed, extract

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_image = os.path.join(script_dir, "pic", "lena.jpeg")
    output_image = os.path.join(script_dir, "pic", "lena_watermark.jpeg")
    test_watermark = 123456789

    # 嵌入水印
    embed(input_image, output_image, test_watermark)
    print(f"成功嵌入水印: {test_watermark}")

    # 计算PSNR (峰值信噪比)
    original = cv2.imread(input_image)
    watermarked = cv2.imread(output_image)
    psnr_value = cv2.PSNR(original, watermarked)
    print(f"原始图像与水印图像的PSNR值: {psnr_value:.2f} dB")

    # 提取水印
    extracted_watermark = extract(output_image)
    print(f"提取到的水印: {extracted_watermark}")

    # 验证结果
    if extracted_watermark == test_watermark:
        print("水印功能验证成功!")
    else:
        print(f"水印验证失败: 原始值 {test_watermark}, 提取值 {extracted_watermark}")

if __name__ == "__main__":
    main()