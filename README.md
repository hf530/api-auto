#api-auto 接口自动化测试框架

基于Python + pytest + requests搭建的接口自动化测试框架

## 技术栈
- Python 3
- requests
- pytest
- PyYAML
- pytest-html

## 覆盖功能
- GET/POST接口请求封装
- 断言校验（状态码 + 业务字段）
- 参数化 YAML 数据驱动
- Headers / Token 鉴权
- Fixture 前置/后置清理（yield）
- mark标签 与 skip跳过
- 一键生成 HTML 测试报告

## 目录结构
- 'conftest.py':公共fixture、基础地址、前后置清理
- 'utils/request_util.py':请求工具封装
- 'data.yaml':YAML 测试数据
- 'test_*.py':各场景测试用例
- '.gitignore':忽略虚拟环境、缓存、测试报告

## 运行方式
、、、bash
pytest
、、、

生成 HTML报告：
、、、bash
pytest --html=report.html --self-contained-html
