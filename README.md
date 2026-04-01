# BaoStockClass - 证券宝统一接口类

## 📚 概述
通过python api 获取证券宝提供的股票数据



<!-- 安装证券宝pip install baostock -->

测试脚本：运行 `python test_baostock_class.py`

## ✨ 主要特性

### 1. **统一代码**
- ✅ 统一的登录/登出管理
- ✅ 统一的错误处理机制
- ✅ 统一的数据处理流程
- ✅ 统一的 CSV 导出功能

### 2. **智能文件名生成** 🆕
所有查询方法支持自动生成带时间戳的文件名，格式为：
```
{函数名}{中文描述}{时间戳}.csv
```

**示例：**
- `query_adjust_factor` → `adjust_factor 获取复权因子数据 202604010323.csv`
- `query_hs300_stocks` → `hs300_stocks 沪深 300 成分股 202604010323.csv`
- `query_balance_data` → `balance_data 偿债能力数据 202604010323.csv`


## 🏗️ 类结构设计

```
BaoStockManager
├── __init__(auto_login)          # 初始化（可选自动登录）
├── login()                        # 登录系统
├── logout()                       # 登出系统
├── _generate_filepath()           # 🆕 生成带时间戳的文件名
├── _process_result(rs)            # 处理查询结果
├── export_to_csv(df, filepath)    # 导出 CSV
│
├── 指数成分股查询 (3 个方法)
│   ├── query_hs300_stocks()       # 沪深 300
│   ├── query_sz50_stocks()        # 上证 50
│   └── query_zz500_stocks()       # 中证 500
│
├── 财务数据查询 (6 个方法)
│   ├── query_balance_data()       # 偿债能力
│   ├── query_profit_data()        # 盈利能力
│   ├── query_cash_flow_data()     # 现金流量
│   ├── query_operation_data()     # 营运能力
│   ├── query_growth_data()        # 成长能力
│   └── query_dupont_data()        # 杜邦指数
│
├── 市场数据查询 (4 个方法)
│   ├── query_stock_basic()        # 证券基本资料
│   ├── query_all_stock()          # 全部证券信息
│   ├── query_trade_dates()        # 交易日信息
│   └── query_stock_industry()     # 行业分类
│
├── 经济数据查询 (2 个方法)
│   ├── query_money_supply_data_month()    # 货币供应量 (月)
│   └── query_money_supply_data_year()     # 货币供应量 (年)
│
├── 公司报告查询 (3 个方法)
│   ├── query_dividend_data()              # 除权除息
│   ├── query_forecast_report()            # 业绩预告
│   └── query_performance_express_report() # 业绩快报
│
└── K 线数据查询 (3 个方法)
    ├── query_history_k_data_plus()        # 历史 K 线
    ├── query_adjust_factor()              # 复权因子
    └── download_all_stock_kdata()         # 批量 K 线下载
```

## 🚀 快速开始

### 1. 基本使用

```python
from BaoStockClass import BaoStockManager

manager = BaoStockManager()

# 获取沪深 300 成分股 - 自动生成文件名：hs300_stocks 沪深 300 成分股 202604010323.csv
hs300_data = manager.query_hs300_stocks(export_csv=True)
print(hs300_data)

manager.logout()
```

### 2. 手动指定文件名（覆盖默认行为）

```python
from BaoStockClass import BaoStockManager

manager = BaoStockManager()

# 使用自定义文件名
hs300_data = manager.query_hs300_stocks(
    export_csv=True, 
    filepath="D:/my_custom_hs300.csv"
)

manager.logout()
```

### 3. 查询财务数据

```python
from BaoStockClass import BaoStockManager

manager = BaoStockManager()

# 查询浦发银行的财务指标 - 自动生成带时间戳的文件名
balance = manager.query_balance_data(
    code="sz.000001",
    year=2019,
    quarter=2,
    export_csv=True  # 自动生成：balance_data 偿债能力数据 202604010323.csv
)

profit = manager.query_profit_data(
    code="sz.000001",
    year=2019,
    quarter=2,
    export_csv=True  # 自动生成：profit_data 盈利能力数据 202604010323.csv
)

cashflow = manager.query_cash_flow_data(
    code="sz.000001",
    year=2019,
    quarter=2,
    export_csv=True  # 自动生成：cash_flow_data 现金流量数据 202604010323.csv
)

manager.logout()
```

### 4. 查询经济数据

```python
from BaoStockClass import BaoStockManager

manager = BaoStockManager()

# 查询 Shibor 数据 - 自动生成文件名
# shibor = manager.query_shibor_data(
#     start_date="2020-01-01",
#     end_date="2020-12-31",
#     export_csv=True  # 自动生成：shibor_data 银行间同业拆放利率 202604010323.csv
# )
# 
# # 查询货币供应量
# money_supply = manager.query_money_supply_data_month(
#     start_date="2020-01",
#     end_date="2020-12",
#     export_csv=True  # 自动生成：money_supply_data_month 货币供应量月度 202604010323.csv
# )

manager.logout()
```

### 5. 批量查询

```python
from BaoStockClass import BaoStockManager

manager = BaoStockManager()

# 批量查询多只股票
stock_codes = ["sz.000001", "sh.600000", "sz.000002"]

for code in stock_codes:
    print(f"\n分析股票：{code}")
    
    # 获取基本资料 - 每次调用生成不同的文件名
    basic = manager.query_stock_basic(code=code, export_csv=True)
    print(f"股票名称：{basic['code_name'].values[0]}")
    
    # 获取财务数据 - 每次调用生成不同的文件名
    profit = manager.query_profit_data(code=code, year=2019, quarter=2, export_csv=True)
    print(f"ROE: {profit['roeAvg'].values[0] if len(profit) > 0 else 'N/A'}")

manager.logout()
```

### 6. 下载全部股票的 K 线数据

```python
from BaoStockClass import BaoStockManager

manager = BaoStockManager()

# 下载指定日期所有股票的 K 线数据
kdata = manager.download_all_stock_kdata(
    date="2020-05-08",
    fields="date,code,open,high,low,close,volume",
    export_csv=True  # 自动生成：all_stock_kdata 全部股票 K 线数据 202604010323.csv
)

manager.logout()
```

## 📋 API 参数说明

### 通用参数

| 参数名 | 类型 | 默认值 | 说明 |
|--------|------|--------|------|
| `export_csv` | bool | False | 是否导出到 CSV 文件 |
| `filepath` | str | None | CSV 文件保存路径。<br>• `None`: 自动生成 `{函数名}{中文描述}{时间戳}.csv`<br>• 指定路径：使用自定义文件名 |

### 日期格式

| 格式 | 示例 | 适用场景 |
|------|------|---------|
| YYYY-MM-DD | 2020-01-01 | 日频数据 |
| YYYY-MM | 2020-01 | 月频数据 |
| YYYY | 2020 | 年频数据 |

### 股票代码格式

- 深交所股票：`sz.000001`
- 上交所股票：`sh.600000`

### 文件名生成规则 🆕

所有查询方法在不指定 `filepath` 参数时，会自动生成文件名：

```python
# 内部实现
def _generate_filepath(self, func_name: str, description: str) -> str:
    timestamp = datetime.now().strftime('%Y%m%d%H%M')
    filename = f"{func_name}{description}{timestamp}.csv"
    return f"D:/{filename}"
```

**示例：**

| 方法名 | 中文描述 | 生成的文件名 |
|--------|---------|-------------|
| `query_hs300_stocks()` | 沪深 300 成分股 | `hs300_stocks 沪深 300 成分股 202604010323.csv` |
| `query_adjust_factor()` | 获取复权因子数据 | `adjust_factor 获取复权因子数据 202604010323.csv` |
| `query_balance_data()` | 偿债能力数据 | `balance_data 偿债能力数据 202604010323.csv` |

## 🔧 高级功能

### 手动控制登录

```python
# 不自动登录
manager = BaoStockManager(auto_login=False)

# 需要时手动登录
manager.login()

# 使用完毕后登出
manager.logout()
```

### 自定义数据处理

```python
manager = BaoStockManager()

# 执行查询
rs = bs.query_hs300_stocks()

# 使用内部方法处理结果
data = manager._process_result(rs)

# 进行自定义处理
# ...

manager.logout()
```

## 📦 依赖项安装

```bash
#pip install baostock
#pip install pandas

## 安装
安装uv   curl -LsSf https://astral.sh/uv/install.sh | sh

安装uv后：uv sync

(国内加速) uv sync --index-url https://pypi.tuna.tsinghua.edu.cn/simple
```

## ⚠️ 注意事项

1. **登录状态管理**：每个查询方法不需要单独登录，由类统一管理
2. **CSV 导出路径**：确保 D:/ 目录存在且有写权限（或修改为其他路径）
3. **时间戳格式**：`YYYYMMDDHHMM`（年月日时分），确保文件名唯一性
4. **内存使用**：批量下载大量股票数据时注意内存占用
5. **API 调用限制**：遵循证券宝官网的调用频率限制

## 🐛 错误处理

类中已内置错误处理，会自动打印错误码和错误信息：

```python
try:
    manager = BaoStockManager()
    data = manager.query_stock_basic(code="invalid_code")
except Exception as e:
    print(f"发生错误：{e}")
finally:
    manager.logout()
```

## 📝 完整示例

### 示例 1: 基本使用（自动生成文件名）

```python
from BaoStockClass import BaoStockManager

manager = BaoStockManager()

# 获取沪深 300 成分股 - 自动生成带时间戳的文件名
hs300_data = manager.query_hs300_stocks(export_csv=True)
print(f"沪深 300 成分股数量：{len(hs300_data)}")

# 获取证券基本资料 - 自动生成带时间戳的文件名
stock_basic = manager.query_stock_basic(code="sz.000001", export_csv=True)
print(stock_basic)

# 获取偿债能力数据 - 自动生成带时间戳的文件名
balance_data = manager.query_balance_data(
    code="sz.000001",
    year=2019,
    quarter=2,
    export_csv=True
)
print(balance_data)

manager.logout()
```

### 示例 2: 批量查询

```python
from BaoStockClass import BaoStockManager

manager = BaoStockManager()

# 批量查询多只股票
codes = ["sz.000001", "sh.600000"]
for code in codes:
    print(f"\n查询股票：{code}")
    
    # 每次调用都会生成不同的文件名
    profit = manager.query_profit_data(code=code, year=2017, quarter=2, export_csv=True)
    print(f"盈利能力数据：{len(profit)} 条")
    
    cashflow = manager.query_cash_flow_data(code=code, year=2017, quarter=2, export_csv=True)
    print(f"现金流量数据：{len(cashflow)} 条")

manager.logout()
```

### 示例 3: 获取经济数据

```python
from BaoStockClass import BaoStockManager

manager = BaoStockManager()

# 查询 Shibor 数据 - 自动生成文件名
shibor = manager.query_shibor_data(
    start_date="2015-01-01",
    end_date="2019-12-31",
    export_csv=True
)
print(f"Shibor 数据：{len(shibor)} 条")

# 查询货币供应量 - 自动生成文件名
money_supply = manager.query_money_supply_data_month(
    start_date="2010-01",
    end_date="2019-12",
    export_csv=True
)
print(f"货币供应量月度数据：{len(money_supply)} 条")

manager.logout()
```

查看 `BaoStockClass.py` 文件底部的 `__main__` 部分，包含 3 个完整的运行示例。

## 🔄 版本历史

- **v1.0** (2026-04-01): 🆕 添加动态文件名生成功能
  - 所有查询方法支持自动生成带时间戳的文件名
  - 文件名格式：`{函数名}{中文描述}{时间戳}.csv`
  - 支持手动指定文件名覆盖默认行为
  

## 📞 更多信息

- 证券宝官网：http://baostock.com/
- API 文档：http://baostock.com/baostock/index.php/Python_API%E6%96%87%E6%A1%A3
