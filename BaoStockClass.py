import baostock as bs
import pandas as pd
from typing import Optional, List, Dict
from datetime import datetime


class BaoStockManager:
    """
    证券宝数据管理统一接口类
    
    整合了所有查询功能，提供统一的调用接口
    支持自动登录/登出、错误处理、数据导出等功能
    """
    
    def __init__(self, auto_login: bool = True):
        """
        初始化 BaoStockManager
        
        Args:
            auto_login: 是否自动登录，默认为 True
        """
        self.is_logged_in = False
        if auto_login:
            self.login()
    
    def login(self) -> tuple:
        """
        登录系统
        
        Returns:
            登录响应对象
        """
        lg = bs.login()
        self.is_logged_in = True
        print(f'login respond error_code: {lg.error_code}')
        print(f'login respond  error_msg: {lg.error_msg}')
        return lg
    
    def logout(self):
        """登出系统"""
        bs.logout()
        self.is_logged_in = False
    
    def _generate_filepath(self, func_name: str, description: str, extension: str = '.csv') -> str:
        """
        生成文件路径，格式：函数名 + 中文描述 + 时间戳
        
        Args:
            func_name: 函数名（不含 query_ 前缀）
            description: 中文描述
            extension: 文件扩展名
            
        Returns:
            生成的文件路径
        """
        timestamp = datetime.now().strftime('%Y%m%d%H%M')
        filename = f"{func_name}{description}{timestamp}{extension}"
        return f"D:/{filename}"
    
    def _process_result(self, rs: object, show_error: bool = True) -> pd.DataFrame:
        """
        处理查询结果，转换为 DataFrame
        
        Args:
            rs: 查询结果集
            show_error: 是否显示错误信息
            
        Returns:
            pandas DataFrame 格式的结果
        """
        if show_error:
            print(f'query respond error_code: {rs.error_code}')
            print(f'query respond  error_msg: {rs.error_msg}')
        
        data_list = []
        while (rs.error_code == '0') & rs.next():
            data_list.append(rs.get_row_data())
        
        return pd.DataFrame(data_list, columns=rs.fields)
    
    def export_to_csv(self, df: pd.DataFrame, filepath: str, encoding: str = 'gbk', 
                     index: bool = False):
        """
        导出数据到 CSV 文件
        
        Args:
            df: 要导出的 DataFrame
            filepath: 文件路径
            encoding: 文件编码，默认 gbk
            index: 是否导出索引，默认 False
        """
        df.to_csv(filepath, encoding=encoding, index=index)
        print(f'数据已导出到：{filepath}')
    
    # ==================== 指数成分股查询 ====================
    
    def query_hs300_stocks(self, export_csv: bool = False, 
                          filepath: str = None) -> pd.DataFrame:
        """
        获取沪深 300 成分股
        
        Args:
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            沪深 300 成分股数据
        """
        rs = bs.query_hs300_stocks()
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('hs300_stocks', '沪深 300 成分股')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_sz50_stocks(self, export_csv: bool = False,
                         filepath: str = None) -> pd.DataFrame:
        """
        获取上证 50 成分股
        
        Args:
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            上证 50 成分股数据
        """
        rs = bs.query_sz50_stocks()
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('sz50_stocks', '上证 50 成分股')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_zz500_stocks(self, export_csv: bool = False,
                          filepath: str = None) -> pd.DataFrame:
        """
        获取中证 500 成分股
        
        Args:
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            中证 500 成分股数据
        """
        rs = bs.query_zz500_stocks()
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('zz500_stocks', '中证 500 成分股')
            self.export_to_csv(result, filepath)
        
        return result
    
    # ==================== 财务数据查询 ====================
    
    def query_balance_data(self, code: str, year: int, quarter: int,
                          export_csv: bool = False,
                          filepath: str = None) -> pd.DataFrame:
        """
        获取偿债能力数据（季频）
        
        Args:
            code: 股票代码
            year: 年份
            quarter: 季度
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            偿债能力数据
        """
        rs = bs.query_balance_data(code=code, year=year, quarter=quarter)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('balance_data', '偿债能力数据')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_profit_data(self, code: str, year: int, quarter: int,
                         export_csv: bool = False,
                         filepath: str = None) -> pd.DataFrame:
        """
        获取盈利能力数据（季频）
        
        Args:
            code: 股票代码
            year: 年份
            quarter: 季度
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            盈利能力数据
        """
        rs = bs.query_profit_data(code=code, year=year, quarter=quarter)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('profit_data', '盈利能力数据')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_cash_flow_data(self, code: str, year: int, quarter: int,
                            export_csv: bool = False,
                            filepath: str = None) -> pd.DataFrame:
        """
        获取现金流量数据（季频）
        
        Args:
            code: 股票代码
            year: 年份
            quarter: 季度
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            现金流量数据
        """
        rs = bs.query_cash_flow_data(code=code, year=year, quarter=quarter)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('cash_flow_data', '现金流量数据')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_operation_data(self, code: str, year: int, quarter: int,
                            export_csv: bool = False,
                            filepath: str = None) -> pd.DataFrame:
        """
        获取营运能力数据（季频）
        
        Args:
            code: 股票代码
            year: 年份
            quarter: 季度
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            营运能力数据
        """
        rs = bs.query_operation_data(code=code, year=year, quarter=quarter)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('operation_data', '营运能力数据')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_growth_data(self, code: str, year: int, quarter: int,
                         export_csv: bool = False,
                         filepath: str = None) -> pd.DataFrame:
        """
        获取成长能力数据（季频）
        
        Args:
            code: 股票代码
            year: 年份
            quarter: 季度
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            成长能力数据
        """
        rs = bs.query_growth_data(code=code, year=year, quarter=quarter)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('growth_data', '成长能力数据')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_dupont_data(self, code: str, year: int, quarter: int,
                         export_csv: bool = False,
                         filepath: str = None) -> pd.DataFrame:
        """
        获取杜邦指数数据（季频）
        
        Args:
            code: 股票代码
            year: 年份
            quarter: 季度
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            杜邦指数数据
        """
        rs = bs.query_dupont_data(code=code, year=year, quarter=quarter)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('dupont_data', '杜邦指数数据')
            self.export_to_csv(result, filepath)
        
        return result
    
    # ==================== 市场数据查询 ====================
    
    def query_stock_basic(self, code: str = None, code_name: str = None,
                         export_csv: bool = False,
                         filepath: str = None) -> pd.DataFrame:
        """
        获取证券基本资料
        
        Args:
            code: 股票代码
            code_name: 股票名称（支持模糊查询）
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            证券基本资料
        """
        if code:
            rs = bs.query_stock_basic(code=code)
        elif code_name:
            rs = bs.query_stock_basic(code_name=code_name)
        else:
            raise ValueError("必须提供 code 或 code_name 参数")
        
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('stock_basic', '证券基本资料')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_all_stock(self, day: str,
                       export_csv: bool = False,
                       filepath: str = None) -> pd.DataFrame:
        """
        获取证券信息（指定日期）
        
        Args:
            day: 查询日期
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            证券信息
        """
        rs = bs.query_all_stock(day=day)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('all_stock', '证券信息')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_trade_dates(self, start_date: str, end_date: str,
                         export_csv: bool = False,
                         filepath: str = None) -> pd.DataFrame:
        """
        获取交易日信息
        
        Args:
            start_date: 开始日期
            end_date: 结束日期
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            交易日信息
        """
        rs = bs.query_trade_dates(start_date=start_date, end_date=end_date)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('trade_dates', '交易日信息')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_stock_industry(self, export_csv: bool = False,
                            filepath: str = None) -> pd.DataFrame:
        """
        获取行业分类数据
        
        Args:
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            行业分类数据
        """
        rs = bs.query_stock_industry()
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('stock_industry', '行业分类数据')
            self.export_to_csv(result, filepath)
        
        return result
    
    # ==================== 经济数据查询 ====================
    
    def query_money_supply_data_month(self, start_date: str, end_date: str,
                                     export_csv: bool = False,
                                     filepath: str = None) -> pd.DataFrame:
        """
        获取货币供应量（月度）
        
        Args:
            start_date: 开始日期（格式：YYYY-MM）
            end_date: 结束日期（格式：YYYY-MM）
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            货币供应量月度数据
        """
        rs = bs.query_money_supply_data_month(start_date=start_date, end_date=end_date)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('money_supply_data_month', '货币供应量月度')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_money_supply_data_year(self, start_date: str, end_date: str,
                                    export_csv: bool = False,
                                    filepath: str = None) -> pd.DataFrame:
        """
        获取货币供应量（年度余额）
        
        Args:
            start_date: 开始年份（格式：YYYY）
            end_date: 结束年份（格式：YYYY）
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            货币供应量年度数据
        """
        rs = bs.query_money_supply_data_year(start_date=start_date, end_date=end_date)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('money_supply_data_year', '货币供应量年度')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_shibor_data(self, start_date: str, end_date: str,
                         export_csv: bool = False,
                         filepath: str = None) -> pd.DataFrame:
        """
        获取银行间同业拆放利率
        
        Args:
            start_date: 开始日期（格式：YYYY-MM-DD）
            end_date: 结束日期（格式：YYYY-MM-DD）
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            Shibor 数据
        """
        rs = bs.query_shibor_data(start_date=start_date, end_date=end_date)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('shibor_data', '银行间同业拆放利率')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_deposit_rate_data(self, start_date: str, end_date: str,
                               export_csv: bool = False,
                               filepath: str = None) -> pd.DataFrame:
        """
        获取存款利率
        
        Args:
            start_date: 开始日期（格式：YYYY-MM-DD）
            end_date: 结束日期（格式：YYYY-MM-DD）
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            存款利率数据
        """
        rs = bs.query_deposit_rate_data(start_date=start_date, end_date=end_date)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('deposit_rate_data', '存款利率')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_loan_rate_data(self, start_date: str, end_date: str,
                            export_csv: bool = False,
                            filepath: str = None) -> pd.DataFrame:
        """
        获取贷款利率
        
        Args:
            start_date: 开始日期（格式：YYYY-MM-DD）
            end_date: 结束日期（格式：YYYY-MM-DD）
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            贷款利率数据
        """
        rs = bs.query_loan_rate_data(start_date=start_date, end_date=end_date)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('loan_rate_data', '贷款利率')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_required_reserve_ratio_data(self, start_date: str, end_date: str,
                                         export_csv: bool = False,
                                         filepath: str = None) -> pd.DataFrame:
        """
        获取存款准备金率
        
        Args:
            start_date: 开始日期（格式：YYYY-MM-DD）
            end_date: 结束日期（格式：YYYY-MM-DD）
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            存款准备金率数据
        """
        rs = bs.query_required_reserve_ratio_data(start_date=start_date, end_date=end_date)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('required_reserve_ratio_data', '存款准备金率')
            self.export_to_csv(result, filepath)
        
        return result
    
    # ==================== 公司报告查询 ====================
    
    def query_dividend_data(self, code: str, year: str, year_type: str = "report",
                           export_csv: bool = False,
                           filepath: str = None) -> pd.DataFrame:
        """
        获取除权除息信息
        
        Args:
            code: 股票代码
            year: 年份
            year_type: 年份类型（report: 年报，其他）
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            除权除息数据
        """
        rs = bs.query_dividend_data(code=code, year=year, yearType=year_type)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('dividend_data', '除权除息信息')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_forecast_report(self, code: str, start_date: str, end_date: str,
                             export_csv: bool = False,
                             filepath: str = None) -> pd.DataFrame:
        """
        获取公司业绩预告
        
        Args:
            code: 股票代码
            start_date: 开始日期
            end_date: 结束日期
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            业绩预告数据
        """
        rs = bs.query_forecast_report(code, start_date, end_date)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('forecast_report', '公司业绩预告')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_performance_express_report(self, code: str, start_date: str, end_date: str,
                                        export_csv: bool = False,
                                        filepath: str = None) -> pd.DataFrame:
        """
        获取公司业绩快报
        
        Args:
            code: 股票代码
            start_date: 开始日期
            end_date: 结束日期
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            业绩快报数据
        """
        rs = bs.query_performance_express_report(code, start_date, end_date)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('performance_express_report', '公司业绩快报')
            self.export_to_csv(result, filepath)
        
        return result
    
    # ==================== K 线数据查询 ====================
    
    def query_history_k_data_plus(self, code: str, fields: str,
                                  start_date: str, end_date: str,
                                  export_csv: bool = False,
                                  filepath: str = None) -> pd.DataFrame:
        """
        获取历史 K 线数据
        
        Args:
            code: 股票代码
            fields: 数据字段，如 "date,code,open,high,low,close"
            start_date: 开始日期
            end_date: 结束日期
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            K 线数据
        """
        rs = bs.query_history_k_data_plus(code, fields, start_date, end_date)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('history_k_data_plus', '历史 K 线数据')
            self.export_to_csv(result, filepath)
        
        return result
    
    def query_adjust_factor(self, code: str, start_date: str, end_date: str,
                           export_csv: bool = False,
                           filepath: str = None) -> pd.DataFrame:
        """
        获取复权因子数据
        
        Args:
            code: 股票代码
            start_date: 开始日期
            end_date: 结束日期
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            复权因子数据
        """
        rs = bs.query_adjust_factor(code=code, start_date=start_date, end_date=end_date)
        result = self._process_result(rs)
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('adjust_factor', '获取复权因子数据')
            self.export_to_csv(result, filepath)
        
        return result
    
    def download_all_stock_kdata(self, date: str,
                                fields: str = "date,code,open,high,low,close",
                                export_csv: bool = True,
                                filepath: str = None) -> pd.DataFrame:
        """
        获取指定日期全部股票的日 K 线数据
        
        Args:
            date: 查询日期
            fields: 数据字段
            export_csv: 是否导出到 CSV
            filepath: CSV 文件路径，默认使用函数名 + 中文描述 + 时间戳
            
        Returns:
            全部股票的 K 线数据
        """
        # 获取指定日期的所有股票
        stock_rs = bs.query_all_stock(date)
        stock_df = stock_rs.get_data()
        
        data_df = pd.DataFrame()
        for code in stock_df["code"]:
            print(f"Downloading: {code}")
            k_rs = bs.query_history_k_data_plus(code, fields, date, date)
            data_df = data_df.append(k_rs.get_data())
        
        if export_csv:
            if filepath is None:
                filepath = self._generate_filepath('all_stock_kdata', '全部股票 K 线数据')
            self.export_to_csv(data_df, filepath)
        
        return data_df


# ==================== 便捷函数 ====================

def create_baostock_manager(auto_login: bool = True) -> BaoStockManager:
    """
    创建 BaoStockManager 实例的便捷函数
    
    Args:
        auto_login: 是否自动登录
        
    Returns:
        BaoStockManager 实例
    """
    return BaoStockManager(auto_login=auto_login)


# ==================== 主程序示例 ====================

if __name__ == '__main__':
    # 示例 1: 基本使用
    print("=" * 50)
    print("示例 1: 基本使用")
    print("=" * 50)
    
    manager = BaoStockManager()
    
    # 获取沪深 300 成分股 - 自动生成带时间戳的文件名
    hs300_data = manager.query_hs300_stocks(export_csv=True)
    print(f"沪深 300 成分股数量：{len(hs300_data)}")
    
    # 获取证券基本资料 - 自动生成带时间戳的文件名
    stock_basic = manager.query_stock_basic(code="sz.000001", export_csv=True)
    print(stock_basic)
    
    # 获取偿债能力数据 - 自动生成带时间戳的文件名
    balance_data = manager.query_balance_data(code="sz.000001", year=2019, quarter=2, 
                                              export_csv=True)
    print(balance_data)
    
    manager.logout()
    
    # 示例 2: 批量查询
    print("\n" + "=" * 50)
    print("示例 2: 批量查询")
    print("=" * 50)
    
    manager2 = BaoStockManager()
    
    # 查询多个财务指标
    codes = ["sz.000001", "sh.600000"]
    for code in codes:
        print(f"\n查询股票：{code}")
        
        profit = manager2.query_profit_data(code=code, year=2017, quarter=2)
        print(f"盈利能力数据：{len(profit)} 条")
        
        cashflow = manager2.query_cash_flow_data(code=code, year=2017, quarter=2)
        print(f"现金流量数据：{len(cashflow)} 条")
    
    manager2.logout()
    
    # 示例 3: 获取经济数据
    print("\n" + "=" * 50)
    print("示例 3: 获取经济数据")
    print("=" * 50)
    
    manager3 = BaoStockManager()
    
    shibor = manager3.query_shibor_data(start_date="2015-01-01", end_date="2019-12-31")
    print(f"Shibor 数据：{len(shibor)} 条")
    
    money_supply = manager3.query_money_supply_data_month(
        start_date="2010-01", end_date="2019-12"
    )
    print(f"货币供应量月度数据：{len(money_supply)} 条")
    
    manager3.logout()
    
    print("\n所有示例执行完成！")
