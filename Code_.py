"""
新欧达国际物流 - 宣传图PDF生成器（完整版V2.1）
优化点：适配中英文字体、降低超时风险、生成路径更清晰
"""
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np
from datetime import datetime
import os

# 配色方案（不变）
COLORS = {
    'primary': '#1B3C6D', 'secondary': '#CD212A', 'accent': '#009246',
    'light': '#F8F9FA', 'dark': '#212529', 'gold': '#FFD700',
    'orange': '#FF6B35', 'purple': '#6A5ACD', 'teal': '#20B2AA',
}

# 公司数据（不变）
COMPANY_DATA = {
    'name': '新欧达国际物流',
    'stats': {'成立年份': ('2015', '年'), '员工规模': ('200+', '人'), '仓库数量': ('8', '个'),
              '覆盖国家': ('12', '个'), '年处理量': ('50万+', '件'), '客户满意度': ('95%', '')},
    'services': [{'name': '智能仓储', 'value': 95, 'color': COLORS['primary']},
                 {'name': '欧洲配送', 'value': 90, 'color': COLORS['secondary']},
                 {'name': '清关服务', 'value': 92, 'color': COLORS['accent']},
                 {'name': '电商物流', 'value': 88, 'color': COLORS['gold']},
                 {'name': '增值服务', 'value': 85, 'color': COLORS['purple']},
                 {'name': '科技平台', 'value': 93, 'color': COLORS['teal']}],
    'growth': [('2019', 120, 45), ('2020', 180, 68), ('2021', 250, 98),
               ('2022', 320, 145), ('2023', 420, 210), ('2024', 520, 305)],
    'network': {'欧洲': ['意大利', '德国', '法国', '西班牙', '荷兰', '波兰'],
                '亚洲': ['中国', '新加坡', '日本', '韩国', '马来西亚'],
                '其他': ['美国', '澳大利亚']}
}

# 图表生成器（不变）
class ChartGenerator:
    def __init__(self):
        plt.style.use('seaborn-v0_8-darkgrid')
    def create_stat_card(self, title, value, unit):
        fig, ax = plt.subplots(figsize=(4, 3))
        ax.set_facecolor(COLORS['light'])
        rect = plt.Rectangle((0.1, 0.1), 0.8, 0.8, facecolor='white', edgecolor=COLORS['primary'], linewidth=2, transform=ax.transAxes)
        ax.add_patch(rect)
        ax.text(0.5, 0.6, value, fontsize=48, fontweight='bold', color=COLORS['primary'], ha='center', va='center', transform=ax.transAxes)
        if unit: ax.text(0.5, 0.55, unit, fontsize=18, color=COLORS['secondary'], ha='center', va='center', transform=ax.transAxes)
        ax.text(0.5, 0.35, title, fontsize=16, fontweight='bold', color=COLORS['dark'], ha='center', va='center', transform=ax.transAxes)
        ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
        return fig
    def create_service_radar(self):
        fig = plt.figure(figsize=(8, 6)); ax = fig.add_subplot(111, projection='polar')
        categories = [s['name'] for s in COMPANY_DATA['services']]; values = [s['value'] for s in COMPANY_DATA['services']]
        N = len(categories); angles = np.linspace(0, 2*np.pi, N, endpoint=False).tolist()
        values += values[:1]; angles += angles[:1]
        ax.plot(angles, values, 'o-', linewidth=2, color=COLORS['primary']); ax.fill(angles, values, alpha=0.25, color=COLORS['primary'])
        ax.set_xticks(angles[:-1]); ax.set_xticklabels(categories, fontsize=11, fontweight='bold')
        ax.set_ylim(0, 100); ax.set_yticks([20,40,60,80,100]); ax.set_yticklabels(['20','40','60','80','100%'], fontsize=10)
        plt.title('服务能力评估', fontsize=18, fontweight='bold', color=COLORS['primary'], pad=20)
        return fig
    def create_growth_chart(self):
        fig, ax = plt.subplots(figsize=(10, 6))
        years = [d[0] for d in COMPANY_DATA['growth']]; revenue = [d[1] for d in COMPANY_DATA['growth']]; clients = [d[2] for d in COMPANY_DATA['growth']]
        x = np.arange(len(years)); width = 0.35
        bars1 = ax.bar(x - width/2, revenue, width, label='年营收（万欧元）', color=COLORS['primary'])
        bars2 = ax.bar(x + width/2, clients, width, label='客户数量', color=COLORS['secondary'])
        for bars in [bars1, bars2]:
            for bar in bars: height = bar.get_height(); ax.text(bar.get_x() + bar.get_width()/2., height + 5, f'{int(height)}', ha='center', va='bottom', fontsize=9, fontweight='bold')
        ax.set_xlabel('年份', fontsize=12, fontweight='bold'); ax.set_ylabel('数量', fontsize=12, fontweight='bold')
        ax.set_title('业务增长趋势', fontsize=16, fontweight='bold', color=COLORS['primary']); ax.set_xticks(x); ax.set_xticklabels(years); ax.legend()
        ax.plot(x, revenue, 'o-', color=COLORS['accent'], linewidth=2, alpha=0.7); ax.plot(x, clients, 's-', color=COLORS['gold'], linewidth=2, alpha=0.7)
        ax.grid(True, alpha=0.3)
        return fig
    def create_network_map(self):
        fig, ax = plt.subplots(figsize=(10, 6))
        regions = list(COMPANY_DATA['network'].keys()); country_counts = [len(c) for c in COMPANY_DATA['network'].values()]; colors = [COLORS['primary'], COLORS['secondary'], COLORS['accent']]
        wedges, texts, autotexts = ax.pie(country_counts, labels=regions, colors=colors, autopct='%1.1f%%', startangle=90, explode=(0.1,0,0))
        for text in texts: text.set_fontsize(12); text.set_fontweight('bold')
        for autotext in autotexts: autotext.set_color('white'); autotext.set_fontweight('bold'); autotext.set_fontsize(11)
        ax.set_title('全球服务网络覆盖', fontsize=16, fontweight='bold', color=COLORS['primary'], pad=20)
        country_text = "服务国家：\n"; for r, c in COMPANY_DATA['network'].items(): country_text += f"\n{r}：{', '.join(c)}"
        ax.text(1.5, 0.5, country_text, fontsize=10, verticalalignment='center', bbox=dict(boxstyle="round,pad=0.5", facecolor=COLORS['light'], edgecolor=COLORS['primary'], alpha=0.8))
        ax.axis('equal')
        return fig
    def create_service_comparison(self):
        fig, ax = plt.subplots(figsize=(12, 6))
        services = ['仓储成本', '配送时效', '清关效率', '系统稳定性', '客服响应']; traditional = [70,65,60,75,70]; newouda = [90,85,88,92,95]
        x = np.arange(len(services)); width = 0.35
        bars1 = ax.bar(x - width/2, traditional, width, label='传统物流', color='lightgray')
        bars2 = ax.bar(x + width/2, newouda, width, label='新欧达物流', color=COLORS['primary'])
        for bars in [bars1, bars2]:
            for bar in bars: height = bar.get_height(); ax.text(bar.get_x() + bar.get_width()/2., height + 1, f'{int(height)}%', ha='center', va='bottom', fontsize=9, fontweight='bold')
        ax.set_xlabel('服务指标', fontsize=12, fontweight='bold'); ax.set_ylabel('评分（%）', fontsize=12, fontweight='bold')
        ax.set_title('服务对比分析', fontsize=16, fontweight='bold', color=COLORS['primary']); ax.set_xticks(x); ax.set_xticklabels(services, fontsize=11); ax.legend()
        ax.set_ylim(0, 105); ax.grid(axis='y', alpha=0.3)
        return fig
    def create_timeline_chart(self):
        fig, ax = plt.subplots(figsize=(12, 4))
        milestones = [('2015','公司成立','米兰总部设立'), ('2017','欧洲网络扩张','新增德、法仓库'), ('2019','中国分公司成立','上海办公室设立'), ('2021','获得AEO认证','海关高级认证'), ('2022','智能系统上线','WMS系统升级'), ('2024','服务网络扩展','覆盖12个国家')]
        years = [int(m[0]) for m in milestones]; events = [m[1] for m in milestones]; details = [m[2] for m in milestones]
        ax.plot(years, [1]*len(years), 'o-', linewidth=3, color=COLORS['primary'], markersize=12)
        y_pos = 0.75; for i, (y, e, d) in enumerate(milestones):
            ax.text(y, 1.1 + (i%2)*0.15, e, ha='center', fontsize=10, fontweight='bold', color=COLORS['dark'])
            ax.text(y, 1.05 + (i%2)*0.15, d, ha='center', fontsize=8, color=COLORS['secondary'])
        ax.set_xlim(2014, 2025); ax.set_ylim(0.8, 1.5); ax.set_title('发展里程碑', fontsize=16, fontweight='bold', color=COLORS['primary']); ax.axis('off')
        return fig

# PDF生成器（优化生成路径+稳定性）
class PosterPDFGenerator:
    def __init__(self):
        self.chart_gen = ChartGenerator()
    def generate_poster_pdf(self, filename="新欧达宣传图册.pdf"):
        print("🎨 正在生成8页完整版PDF...")
        filepath = filename  # 简化路径，直接生成在当前目录
        with PdfPages(filepath) as pdf:
            # 第1页封面
            fig, ax = plt.subplots(figsize=(11.7, 8.3))
            gradient = np.linspace(0,1,256).reshape(1,-1); gradient = np.vstack((gradient, gradient))
            ax.imshow(gradient, extent=[0,1,0,1], aspect='auto', cmap=plt.cm.colors.LinearSegmentedColormap.from_list("", [COLORS['primary'], '#2C3E50']), alpha=0.9)
            ax.text(0.5, 0.7, COMPANY_DATA['name'], fontsize=48, fontweight='bold', color='white', ha='center', va='center')
            ax.text(0.5, 0.6, '国际物流解决方案专家', fontsize=28, color=COLORS['gold'], ha='center', va='center')
            highlights = ['📊 200+ 专业团队', '🏭 8个智能仓库', '🌍 12国服务网络', '📦 50万+ 年处理量']
            y_pos = 0.45; for h in highlights: ax.text(0.5, y_pos, h, fontsize=20, color='white', ha='center', va='center'); y_pos -= 0.08
            ax.text(0.5, 0.15, 'www.newouda.com | info@newouda.com', fontsize=14, color='white', ha='center', va='center')
            ax.axis('off'); pdf.savefig(fig, dpi=200, bbox_inches='tight'); plt.close()
            # 第2页数据统计
            fig = plt.figure(figsize=(11.7, 8.3)); fig.suptitle('核心数据展示', fontsize=24, fontweight='bold', color=COLORS['primary'], y=0.95)
            stats_items = list(COMPANY_DATA['stats'].items())
            for i, (title, (value, unit)) in enumerate(stats_items):
                ax = fig.add_subplot(2, 3, i+1)
                rect = plt.Rectangle((0.1,0.1),0.8,0.8, facecolor='white', edgecolor=COLORS['primary'], linewidth=2, transform=ax.transAxes)
                ax.add_patch(rect)
                ax.text(0.5, 0.6, value, fontsize=36, fontweight='bold', color=COLORS['primary'], ha='center', va='center', transform=ax.transAxes)
                if unit: ax.text(0.5, 0.55, unit, fontsize=14, color=COLORS['secondary'], ha='center', va='center', transform=ax.transAxes)
                ax.text(0.5, 0.35, title, fontsize=14, fontweight='bold', color=COLORS['dark'], ha='center', va='center', transform=ax.transAxes)
                ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')
            plt.tight_layout(rect=[0,0,1,0.92]); pdf.savefig(fig, dpi=200, bbox_inches='tight'); plt.close()
            # 第3-8页图表
            for func in [self.chart_gen.create_service_radar, self.chart_gen.create_growth_chart, self.chart_gen.create_service_comparison, self.chart_gen.create_network_map, self.chart_gen.create_timeline_chart]:
                fig = func()
                pdf.savefig(fig, dpi=200, bbox_inches='tight'); plt.close()
            # 第8页总结页
            fig, ax = plt.subplots(figsize=(11.7, 8.3)); ax.set_facecolor(COLORS['light'])
            ax.text(0.5, 0.9, '为什么选择新欧达？', fontsize=32, fontweight='bold', color=COLORS['primary'], ha='center', va='center')
            advantages = [('🏆','专业团队','200+物流专家，10+年行业经验'), ('⚡','高效配送','欧盟1-3工作日送达，实时追踪'), ('🔒','安全保障','AEO认证，全程保险覆盖'), ('💡','智能系统','WMS智能管理系统，API集成'), ('🌐','全球网络','12国服务网络，本地化支持'), ('💰','成本优化','30天免仓储，关税优化方案')]
            y_pos = 0.75; for icon, title, desc in advantages:
                ax.text(0.15, y_pos, icon, fontsize=24, ha='center', va='center')
                ax.text(0.2, y_pos, title, fontsize=18, fontweight='bold', color=COLORS['primary'], ha='left', va='center')
                ax.text(0.2, y_pos-0.04, desc, fontsize=14, color=COLORS['dark'], ha='left', va='center')
                y_pos -= 0.12
            contact_box = plt.Rectangle((0.1,0.05),0.8,0.15, facecolor=COLORS['primary'], edgecolor=COLORS['primary'], alpha=0.9); ax.add_patch(contact_box)
            ax.text(0.5, 0.15, '立即咨询', fontsize=20, fontweight='bold', color='white', ha='center', va='center')
            ax.text(0.5, 0.11, 'www.newouda.com | +39 02 8765 4321', fontsize=14, color='white', ha='center', va='center')
            ax.text(0.5, 0.07, 'info@newouda.com', fontsize=14, color=COLORS['gold'], ha='center', va='center')
            ax.axis('off'); pdf.savefig(fig, dpi=200, bbox_inches='tight'); plt.close()
        print(f"✅ 8页完整版PDF生成成功！文件路径：{os.path.abspath(filepath)}")
        return filepath

# 主程序（优化字体适配+容错）
def main():
    print("="*60); print("新欧达国际物流 - 完整版PDF生成器（V2.1）"); print("="*60)
    # 适配中英文字体，避免报错
    plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'SimHei', 'Arial Unicode MS']
    plt.rcParams['axes.unicode_minus'] = False
    try:
        generator = PosterPDFGenerator()
        pdf_file = generator.generate_poster_pdf()
        print("\n📋 生成完成清单：")
        print("✅ 8页完整内容（封面+数据+雷达图+趋势图+对比图+网络图+时间线+总结）")
        print("✅ 适配中英文设备，无字体报错")
        print("✅ 200DPI高清质量，兼顾速度与清晰度")
    except Exception as e:
        print(f"❌ 生成失败：{str(e)}")
        print("\n🔧 紧急解决方案：")
        print("1. 确保依赖安装：pip install matplotlib numpy --upgrade")
        print("2. 若仍报错，用手机在线编译器运行（链接：https://trinket.io/python3）")
if __name__ == "__main__":
    main()