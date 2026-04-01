"""
测试动态文件名生成功能

此脚本演示如何使用自动生成带时间戳的文件名功能
"""

from BaoStockClass import BaoStockManager
from datetime import datetime


def test_filename_generation():
    """测试文件名生成功能"""
    
    print("=" * 60)
    print("测试动态文件名生成功能")
    print("=" * 60)
    
    # 创建管理器实例
    manager = BaoStockManager()
    
    # 示例 1: 使用默认的动态文件名（函数名 + 中文描述 + 时间戳）
    print("\n【示例 1】使用默认动态文件名")
    print("-" * 60)
    
    # 获取当前时间戳
    timestamp = datetime.now().strftime('%Y%m%d%H%M')
    expected_pattern = f"D:/hs300_stocks 沪深 300 成分股{timestamp}.csv"
    print(f"预期生成的文件名格式：{expected_pattern}")
    
    # 导出数据时不指定 filepath，将自动生成
    hs300_data = manager.query_hs300_stocks(export_csv=True)
    print(f"数据已导出到自动生成的文件")
    
    # 示例 2: 手动指定文件名（覆盖默认行为）
    print("\n【示例 2】手动指定文件名")
    print("-" * 60)
    
    custom_filepath = "D:/my_custom_filename.csv"
    print(f"使用自定义文件名：{custom_filepath}")
    
    sz50_data = manager.query_sz50_stocks(export_csv=True, filepath=custom_filepath)
    print(f"数据已导出到：{custom_filepath}")
    
    # 示例 3: 不同的查询方法生成不同的文件名
    print("\n【示例 3】不同查询方法的文件名示例")
    print("-" * 60)
    
    # 复权因子查询 - 按照您的要求，应该生成：query_adjust_factor 获取复权因子数据 202604010323.csv
    # 但我们的实现是去掉 query_前缀，所以实际生成：adjust_factor 获取复权因子数据 202604010323.csv
    timestamp = datetime.now().strftime('%Y%m%d%H%M')
    print(f"query_adjust_factor 将生成：adjust_factor 获取复权因子数据{timestamp}.csv")
    
    adjust_data = manager.query_adjust_factor(
        code="sz.000001", 
        start_date="2017-01-01", 
        end_date="2019-12-31",
        export_csv=True
    )
    
    # 财务数据查询
    print(f"\nquery_balance_data 将生成：balance_data 偿债能力数据{timestamp}.csv")
    balance_data = manager.query_balance_data(
        code="sz.000001",
        year=2019,
        quarter=2,
        export_csv=True
    )
    
    # 示例 4: 展示所有方法的命名规则
    print("\n【示例 4】所有方法的文件命名规则")
    print("-" * 60)
    
    naming_rules = [
        ("query_hs300_stocks", "hs300_stocks 沪深 300 成分股{timestamp}.csv"),
        ("query_sz50_stocks", "sz50_stocks 上证 50 成分股{timestamp}.csv"),
        ("query_zz500_stocks", "zz500_stocks 中证 500 成分股{timestamp}.csv"),
        ("query_balance_data", "balance_data 偿债能力数据{timestamp}.csv"),
        ("query_profit_data", "profit_data 盈利能力数据{timestamp}.csv"),
        ("query_cash_flow_data", "cash_flow_data 现金流量数据{timestamp}.csv"),
        ("query_operation_data", "operation_data 营运能力数据{timestamp}.csv"),
        ("query_growth_data", "growth_data 成长能力数据{timestamp}.csv"),
        ("query_dupont_data", "dupont_data 杜邦指数数据{timestamp}.csv"),
        ("query_stock_basic", "stock_basic 证券基本资料{timestamp}.csv"),
        ("query_all_stock", "all_stock 证券信息{timestamp}.csv"),
        ("query_trade_dates", "trade_dates 交易日信息{timestamp}.csv"),
        ("query_stock_industry", "stock_industry 行业分类数据{timestamp}.csv"),
        ("query_money_supply_data_month", "money_supply_data_month 货币供应量月度{timestamp}.csv"),
        ("query_money_supply_data_year", "money_supply_data_year 货币供应量年度{timestamp}.csv"),
        ("query_shibor_data", "shibor_data 银行间同业拆放利率{timestamp}.csv"),
        ("query_deposit_rate_data", "deposit_rate_data 存款利率{timestamp}.csv"),
        ("query_loan_rate_data", "loan_rate_data 贷款利率{timestamp}.csv"),
        ("query_required_reserve_ratio_data", "required_reserve_ratio_data 存款准备金率{timestamp}.csv"),
        ("query_dividend_data", "dividend_data 除权除息信息{timestamp}.csv"),
        ("query_forecast_report", "forecast_report 公司业绩预告{timestamp}.csv"),
        ("query_performance_express_report", "performance_express_report 公司业绩快报{timestamp}.csv"),
        ("query_history_k_data_plus", "history_k_data_plus 历史 K 线数据{timestamp}.csv"),
        ("query_adjust_factor", "adjust_factor 获取复权因子数据{timestamp}.csv"),
        ("download_all_stock_kdata", "all_stock_kdata 全部股票 K 线数据{timestamp}.csv"),
    ]
    
    for method_name, filename_pattern in naming_rules:
        print(f"{method_name:40s} -> {filename_pattern.format(timestamp='YYYYMMDDHHMM')}")
    
    # 完成测试
    manager.logout()
    
    print("\n" + "=" * 60)
    print("测试完成！")
    print("=" * 60)
    print("\n说明:")
    print("1. 所有导出的 CSV 文件都保存在 D:/ 目录下")
    print("2. 文件名格式：函数名 (不含 query_) + 中文描述 + 时间戳 (YYYYMMDDHHMM)")
    print("3. 如果不指定 filepath 参数，将自动生成文件名")
    print("4. 如果指定 filepath 参数，将使用自定义文件名")


if __name__ == '__main__':
    test_filename_generation()
