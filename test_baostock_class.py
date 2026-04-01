"""
BaoStockClass 综合测试脚本

此脚本用于测试 BaoStockManager 类的所有功能
包括：登录/登出、各类数据查询、文件名生成、CSV 导出等
"""

from BaoStockClass import BaoStockManager, create_baostock_manager
from datetime import datetime


def test_basic_login_logout():
    """测试 1: 基本登录和登出功能"""
    print("=" * 70)
    print("测试 1: 基本登录和登出功能")
    print("=" * 70)
    
    # 测试自动登录
    print("\n[测试] 自动登录...")
    manager = BaoStockManager(auto_login=True)
    assert manager.is_logged_in == True, "登录失败"
    print("✓ 自动登录成功")
    
    # 测试手动登出
    print("\n[测试] 手动登出...")
    manager.logout()
    assert manager.is_logged_in == False, "登出失败"
    print("✓ 手动登出成功")
    
    # 测试不自动登录
    print("\n[测试] 不自动登录模式...")
    manager2 = BaoStockManager(auto_login=False)
    assert manager2.is_logged_in == False, "不应该自动登录"
    print("✓ 不自动登录模式正确")
    
    # 测试手动登录
    print("\n[测试] 手动登录...")
    manager2.login()
    assert manager2.is_logged_in == True, "手动登录失败"
    print("✓ 手动登录成功")
    
    manager2.logout()
    print("\n✅ 测试 1 完成！\n")


def test_index_stocks():
    """测试 2: 指数成分股查询"""
    print("=" * 70)
    print("测试 2: 指数成分股查询")
    print("=" * 70)
    
    manager = BaoStockManager()
    
    # 测试沪深 300
    print("\n[测试] 查询沪深 300 成分股...")
    hs300 = manager.query_hs300_stocks(export_csv=False)
    assert len(hs300) > 0, "沪深 300 数据为空"
    print(f"✓ 沪深 300 成分股数量：{len(hs300)}")
    
    # 测试上证 50
    print("\n[测试] 查询上证 50 成分股...")
    sz50 = manager.query_sz50_stocks(export_csv=False)
    assert len(sz50) > 0, "上证 50 数据为空"
    print(f"✓ 上证 50 成分股数量：{len(sz50)}")
    
    # 测试中证 500
    print("\n[测试] 查询中证 500 成分股...")
    zz500 = manager.query_zz500_stocks(export_csv=False)
    assert len(zz500) > 0, "中证 500 数据为空"
    print(f"✓ 中证 500 成分股数量：{len(zz500)}")
    
    manager.logout()
    print("\n✅ 测试 2 完成！\n")


def test_financial_data():
    """测试 3: 财务数据查询"""
    print("=" * 70)
    print("测试 3: 财务数据查询")
    print("=" * 70)
    
    manager = BaoStockManager()
    test_code = "sz.000001"
    test_year = 2019
    test_quarter = 2
    
    # 测试偿债能力
    print(f"\n[测试] 查询 {test_code} 偿债能力数据...")
    balance = manager.query_balance_data(
        code=test_code, 
        year=test_year, 
        quarter=test_quarter,
        export_csv=False
    )
    assert len(balance) > 0, "偿债能力数据为空"
    print(f"✓ 偿债能力数据：{len(balance)} 条")
    
    # 测试盈利能力
    print(f"\n[测试] 查询 {test_code} 盈利能力数据...")
    profit = manager.query_profit_data(
        code=test_code,
        year=test_year,
        quarter=test_quarter,
        export_csv=False
    )
    assert len(profit) > 0, "盈利能力数据为空"
    print(f"✓ 盈利能力数据：{len(profit)} 条")
    
    # 测试现金流量
    print(f"\n[测试] 查询 {test_code} 现金流量数据...")
    cashflow = manager.query_cash_flow_data(
        code=test_code,
        year=test_year,
        quarter=test_quarter,
        export_csv=False
    )
    assert len(cashflow) > 0, "现金流量数据为空"
    print(f"✓ 现金流量数据：{len(cashflow)} 条")
    
    # 测试营运能力
    print(f"\n[测试] 查询 {test_code} 营运能力数据...")
    operation = manager.query_operation_data(
        code=test_code,
        year=test_year,
        quarter=test_quarter,
        export_csv=False
    )
    assert len(operation) > 0, "营运能力数据为空"
    print(f"✓ 营运能力数据：{len(operation)} 条")
    
    # 测试成长能力
    print(f"\n[测试] 查询 {test_code} 成长能力数据...")
    growth = manager.query_growth_data(
        code=test_code,
        year=test_year,
        quarter=test_quarter,
        export_csv=False
    )
    assert len(growth) > 0, "成长能力数据为空"
    print(f"✓ 成长能力数据：{len(growth)} 条")
    
    # 测试杜邦指数
    print(f"\n[测试] 查询 {test_code} 杜邦指数...")
    dupont = manager.query_dupont_data(
        code=test_code,
        year=test_year,
        quarter=test_quarter,
        export_csv=False
    )
    assert len(dupont) > 0, "杜邦指数数据为空"
    print(f"✓ 杜邦指数数据：{len(dupont)} 条")
    
    manager.logout()
    print("\n✅ 测试 3 完成！\n")


def test_market_data():
    """测试 4: 市场数据查询"""
    print("=" * 70)
    print("测试 4: 市场数据查询")
    print("=" * 70)
    
    manager = BaoStockManager()
    
    # 测试证券基本资料
    print("\n[测试] 查询证券基本资料 (sz.000001)...")
    stock_basic = manager.query_stock_basic(code="sz.000001", export_csv=False)
    assert len(stock_basic) > 0, "证券基本资料为空"
    print(f"✓ 证券基本资料：{len(stock_basic)} 条")
    
    # 测试行业分类
    print("\n[测试] 查询行业分类...")
    industry = manager.query_stock_industry(export_csv=False)
    assert len(industry) > 0, "行业分类数据为空"
    print(f"✓ 行业分类：{len(industry)} 条")
    
    # 测试全部证券信息
    print("\n[测试] 查询全部证券信息 (2020-01-01)...")
    all_stock = manager.query_all_stock(day="2020-01-01", export_csv=False)
    print(f"✓ 全部证券信息：{len(all_stock)} 条")
    
    # 测试交易日查询
    print("\n[测试] 查询交易日 (2020-01-01 至 2020-01-31)...")
    trade_dates = manager.query_trade_dates(
        start_date="2020-01-01",
        end_date="2020-01-31",
        export_csv=False
    )
    assert len(trade_dates) > 0, "交易日数据为空"
    print(f"✓ 交易日数量：{len(trade_dates)}")
    
    manager.logout()
    print("\n✅ 测试 4 完成！\n")


def test_economic_data():
    """测试 5: 经济数据查询"""
    print("=" * 70)
    print("测试 5: 经济数据查询")
    print("=" * 70)
    
    manager = BaoStockManager()
    
    # 测试 Shibor 利率
    # print("\n[测试] 查询 Shibor 利率 (2020-01-01 至 2020-01-31)...")
    # shibor = manager.query_shibor_data(
    #     start_date="2020-01-01",
    #     end_date="2020-01-31",
    #     export_csv=False
    # )
    # assert len(shibor) > 0, "Shibor 数据为空"
    # print(f"✓ Shibor 数据：{len(shibor)} 条")
    
    # 测试存款利率
    # print("\n[测试] 查询存款利率 (2020-01-01 至 2020-01-31)...")
    # deposit_rate = manager.query_deposit_rate_data(
    #     start_date="2020-01-01",
    #     end_date="2020-01-31",
    #     export_csv=False
    # )
    # assert len(deposit_rate) > 0, "存款利率数据为空"
    # print(f"✓ 存款利率数据：{len(deposit_rate)} 条")
    
    # 测试贷款利率
    # print("\n[测试] 查询贷款利率 (2020-01-01 至 2020-01-31)...")
    # loan_rate = manager.query_loan_rate_data(
    #     start_date="2020-01-01",
    #     end_date="2020-01-31",
    #     export_csv=False
    # )
    # assert len(loan_rate) > 0, "贷款利率数据为空"
    # print(f"✓ 贷款利率数据：{len(loan_rate)} 条")
    #
    # # 测试存款准备金率
    # print("\n[测试] 查询存款准备金率 (2020-01-01 至 2020-01-31)...")
    # reserve_ratio = manager.query_required_reserve_ratio_data(
    #     start_date="2020-01-01",
    #     end_date="2020-01-31",
    #     export_csv=False
    # )
    # assert len(reserve_ratio) > 0, "存款准备金率数据为空"
    # print(f"✓ 存款准备金率数据：{len(reserve_ratio)} 条")
    
    # 测试货币供应量 (月度)
    print("\n[测试] 查询货币供应量月度 (2020-01 至 2020-03)...")
    money_supply_month = manager.query_money_supply_data_month(
        start_date="2020-01",
        end_date="2020-03",
        export_csv=False
    )
    assert len(money_supply_month) > 0, "货币供应量月度数据为空"
    print(f"✓ 货币供应量月度数据：{len(money_supply_month)} 条")
    
    # 测试货币供应量 (年度)
    print("\n[测试] 查询货币供应量年度 (2018 至 2020)...")
    money_supply_year = manager.query_money_supply_data_year(
        start_date="2018",
        end_date="2020",
        export_csv=False
    )
    assert len(money_supply_year) > 0, "货币供应量年度数据为空"
    print(f"✓ 货币供应量年度数据：{len(money_supply_year)} 条")
    
    manager.logout()
    print("\n✅ 测试 5 完成！\n")


def test_company_reports():
    """测试 6: 公司报告查询"""
    print("=" * 70)
    print("测试 6: 公司报告查询")
    print("=" * 70)
    
    manager = BaoStockManager()
    test_code = "sz.000001"
    
    # 测试除权除息
    print(f"\n[测试] 查询 {test_code} 除权除息信息 (2019)...")
    dividend = manager.query_dividend_data(
        code=test_code,
        year="2019",
        year_type="report",
        export_csv=False
    )
    print(f"✓ 除权除息信息：{len(dividend)} 条")
    
    # 测试业绩预告
    print(f"\n[测试] 查询 {test_code} 业绩预告 (2019-01-01 至 2019-12-31)...")
    forecast = manager.query_forecast_report(
        code=test_code,
        start_date="2019-01-01",
        end_date="2019-12-31",
        export_csv=False
    )
    print(f"✓ 业绩预告：{len(forecast)} 条")
    
    # 测试业绩快报
    print(f"\n[测试] 查询 {test_code} 业绩快报 (2019-01-01 至 2019-12-31)...")
    express_report = manager.query_performance_express_report(
        code=test_code,
        start_date="2019-01-01",
        end_date="2019-12-31",
        export_csv=False
    )
    print(f"✓ 业绩快报：{len(express_report)} 条")
    
    manager.logout()
    print("\n✅ 测试 6 完成！\n")


def test_kline_data():
    """测试 7: K 线数据查询"""
    print("=" * 70)
    print("测试 7: K 线数据查询")
    print("=" * 70)
    
    manager = BaoStockManager()
    test_code = "sz.000001"
    
    # 测试历史 K 线数据
    print(f"\n[测试] 查询 {test_code} 历史 K 线数据 (2020-01-01 至 2020-01-10)...")
    kline = manager.query_history_k_data_plus(
        code=test_code,
        fields="date,code,open,high,low,close",
        start_date="2020-01-01",
        end_date="2020-01-10",
        export_csv=False
    )
    print(f"✓ K 线数据：{len(kline)} 条")
    
    # 测试复权因子
    print(f"\n[测试] 查询 {test_code} 复权因子 (2019-01-01 至 2019-12-31)...")
    adjust_factor = manager.query_adjust_factor(
        code=test_code,
        start_date="2019-01-01",
        end_date="2019-12-31",
        export_csv=False
    )
    print(f"✓ 复权因子数据：{len(adjust_factor)} 条")
    
    manager.logout()
    print("\n✅ 测试 7 完成！\n")


def test_filename_generation():
    """测试 8: 文件名生成功能"""
    print("=" * 70)
    print("测试 8: 文件名生成功能")
    print("=" * 70)
    
    manager = BaoStockManager()
    timestamp = datetime.now().strftime('%Y%m%d%H%M')
    
    # 测试自动生成文件名
    print(f"\n[测试] 自动生成文件名 (时间戳：{timestamp})...")
    
    # 预期文件名
    expected_files = {
        'hs300_stocks': f'D:/hs300_stocks 沪深 300 成分股{timestamp}.csv',
        'balance_data': f'D:/balance_data 偿债能力数据{timestamp}.csv',
        'adjust_factor': f'D:/adjust_factor 获取复权因子数据{timestamp}.csv',
    }
    
    print("\n预期生成的文件名:")
    for key, filepath in expected_files.items():
        print(f"  - {filepath}")
    
    # 实际测试（不真正导出，只验证逻辑）
    print("\n[验证] 文件名生成逻辑...")
    generated_path1 = manager._generate_filepath('hs300_stocks', '沪深 300 成分股')
    generated_path2 = manager._generate_filepath('balance_data', '偿债能力数据')
    generated_path3 = manager._generate_filepath('adjust_factor', '获取复权因子数据')
    
    print(f"✓ 生成路径 1: {generated_path1}")
    print(f"✓ 生成路径 2: {generated_path2}")
    print(f"✓ 生成路径 3: {generated_path3}")
    
    # 验证格式
    assert 'hs300_stocks' in generated_path1
    assert '沪深 300 成分股' in generated_path1
    assert timestamp in generated_path1
    
    print("\n✓ 文件名格式验证通过")
    
    manager.logout()
    print("\n✅ 测试 8 完成！\n")


def test_export_csv():
    """测试 9: CSV 导出功能"""
    print("=" * 70)
    print("测试 9: CSV 导出功能")
    print("=" * 70)
    
    manager = BaoStockManager()
    
    # 测试自定义文件路径导出
    print("\n[测试] 使用自定义文件名导出...")
    custom_path = "D:/test_custom_export.csv"
    print(f"自定义路径：{custom_path}")
    
    hs300 = manager.query_hs300_stocks(
        export_csv=True,
        filepath=custom_path
    )
    print(f"✓ 数据已导出到：{custom_path}")
    
    # 测试默认文件名导出
    print("\n[测试] 使用默认文件名导出...")
    sz50 = manager.query_sz50_stocks(export_csv=True)
    print(f"✓ 数据已导出到默认路径")
    
    manager.logout()
    print("\n✅ 测试 9 完成！\n")


def test_convenient_function():
    """测试 10: 便捷函数"""
    print("=" * 70)
    print("测试 10: 便捷函数")
    print("=" * 70)
    
    # 测试便捷函数创建
    print("\n[测试] 使用便捷函数创建管理器...")
    manager = create_baostock_manager(auto_login=True)
    assert manager.is_logged_in == True
    print("✓ 便捷函数创建成功")
    
    manager.logout()
    print("\n✅ 测试 10 完成！\n")


def run_all_tests():
    """运行所有测试"""
    print("\n" + "=" * 70)
    print("🚀 BaoStockClass 综合测试套件")
    print("=" * 70)
    print(f"开始时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70 + "\n")
    
    try:
        # 运行所有测试
        test_basic_login_logout()
        test_index_stocks()
        test_financial_data()
        test_market_data()
        test_economic_data()
        test_company_reports()
        test_kline_data()
        test_filename_generation()
        test_export_csv()
        test_convenient_function()
        
        # 总结
        print("\n" + "=" * 70)
        print("🎉 所有测试通过！")
        print("=" * 70)
        print(f"结束时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 70)
        
    except AssertionError as e:
        print(f"\n❌ 测试失败：{e}")
        raise
    except Exception as e:
        print(f"\n💥 发生错误：{e}")
        raise


if __name__ == '__main__':
    run_all_tests()
