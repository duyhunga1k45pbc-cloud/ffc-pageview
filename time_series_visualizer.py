import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# 1. Import dữ liệu và xử lý ngày tháng
df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')

# 2. Làm sạch dữ liệu: Loại bỏ 2.5% giá trị cao nhất và 2.5% giá trị thấp nhất
df = df[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975))
]

def draw_line_plot():
    # Sao chép dữ liệu để không ảnh hưởng dữ liệu gốc
    df_line = df.copy()

    # Vẽ biểu đồ
    fig, ax = plt.subplots(figsize=(15, 5))
    ax.plot(df_line.index, df_line['value'], color='red', linewidth=1)

    # Đặt tiêu đề và nhãn
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    # Lưu biểu đồ
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # Chuẩn bị dữ liệu cho biểu đồ cột
    df_bar = df.copy()
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month_name()

    # Nhóm dữ liệu theo năm và tháng, tính trung bình
    df_pivot = df_bar.groupby(['year', 'month'])['value'].mean().unstack()

    # Thứ tự các tháng đúng chuẩn
    months = ['January', 'February', 'March', 'April', 'May', 'June', 
              'July', 'August', 'September', 'October', 'November', 'December']
    df_pivot = df_pivot[months]

    # Vẽ biểu đồ
    fig = df_pivot.plot(kind='bar', figsize=(10, 8), xlabel='Years', ylabel='Average Page Views').get_figure()
    plt.legend(title='Months')

    # Lưu biểu đồ
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Chuẩn bị dữ liệu cho biểu đồ hộp
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Vẽ 2 biểu đồ nằm cạnh nhau
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 8))

    # Biểu đồ theo năm (Trend)
    sns.boxplot(x='year', y='value', data=df_box, ax=ax1)
    ax1.set_title('Year-wise Box Plot (Trend)')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Page Views')

    # Biểu đồ theo tháng (Seasonality)
    # Sắp xếp tháng theo đúng thứ tự lịch
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    sns.boxplot(x='month', y='value', data=df_box, ax=ax2, order=month_order)
    ax2.set_title('Month-wise Box Plot (Seasonality)')
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Page Views')

    # Lưu biểu đồ
    fig.savefig('box_plot.png')
    return fig