# This entrypoint file to be used with Python 3
import time_series_visualizer
from unittest import main

# 1. Chạy các hàm vẽ biểu đồ để kiểm tra kết quả bằng mắt
# Các hàm này sẽ lưu file .png vào thư mục của bạn
time_series_visualizer.draw_line_plot()
time_series_visualizer.draw_bar_plot()
time_series_visualizer.draw_box_plot()

# 2. Tự động chạy các bài kiểm tra trong file test_module.py
# Đây là phần quan trọng nhất để biết bạn có vượt qua bài tập không
main(module='test_module', exit=False)