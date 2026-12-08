# saucedemo-selenium-tests

对 saucedemo.com 进行 Web UI 的自动化测试

[![Run Tests](https://github.com/VioletEVH/saucedemo-selenium-tests/actions/workflows/tests.yml/badge.svg)](https://github.com/VioletEVH/saucedemo-selenium-tests/actions/workflows/tests.yml)

# 在线链接

https://violetevh.github.io/saucedemo-selenium-tests/

# 技术栈

Python 3.12+
Pytest 9.2.0
selenium 4.54.0
allure-pytest 2.16.2
GitHub Actions
GitHub Pages

# 覆盖范围

目前为31个测试用例，针对登录，商品增减，结算，菜单等功能进行测试

## 分类

登录：login 1，测试账户正常登录
购物清单：inventory 3，测试添加，删除商品后，是否成功修改暂存列表
商品增减：shopping 6，测试添加，删除商品，以及购物页面的排序功能
菜单：menu 9，测试菜单打开，链接跳转等状态
结算：checkout 12，测试结算页的不同逻辑的跳转，结算账户的填写状态

# 项目结构

pages.py：存放Page Object（基类和页面类）
conftest.py：分层fixture
test\_\*.py：存放业务测试文件

# 设计

公共逻辑简化，Page Object内采用基类继承，conftest分层制造fixture
显式等待，解决DOM点击状态和CSS动画的冲突
采用环境变量的方式控制无头模式，用于配合CI流程

# 本地运行(bash)

## 创建虚拟环境

` python -m venv .venv`

## 激活venv

`source .venv/Scripts/activate`

## 安装依赖

` pip install -r requirements.txt`

## 开始测试

` HEADLESS=1 pytest --alluredir=allure-results`

- 如果想看到chrome界面，删去HEADLESS=1，关闭无头模式
  此步骤会创建文件夹 allure-results

## 生成报告

`allure serve allure-results`

- 等待打开浏览器查看测试结果

# CI运行

## 触发时机

每次push提交(on: push)

## 流程

- 环境准备：Ubuntu安装Python，Chrome，依赖
- 测试：无头模式运行测试文件
- 生成报告：采用Allure合并历史，生成报告，保留趋势图
- 发布：将报告最终版本发送到Github Pages

## 报告查询

- 默认浏览器跳转Allure报告页
