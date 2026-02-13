#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
阶乘计算脚本
Factorial Calculator

包含递归和迭代两种实现方法
"""

import sys
import argparse
from functools import lru_cache
from typing import Union


def factorial_iterative(n: int) -> int:
    """
    迭代方法计算阶乘
    
    Args:
        n: 非负整数
        
    Returns:
        n的阶乘
        
    Raises:
        ValueError: 当n为负数时
        TypeError: 当n不是整数时
    """
    if not isinstance(n, int):
        raise TypeError("输入必须是整数")
    if n < 0:
        raise ValueError("阶乘未对负数定义")
    if n > 170:
        raise OverflowError("结果太大，超出Python整数处理范围")
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


@lru_cache(maxsize=128)
def factorial_recursive(n: int) -> int:
    """
    递归方法计算阶乘（带缓存优化）
    
    Args:
        n: 非负整数
        
    Returns:
        n的阶乘
    """
    if not isinstance(n, int):
        raise TypeError("输入必须是整数")
    if n < 0:
        raise ValueError("阶乘未对负数定义")
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)


def factorial_math(n: int) -> int:
    """
    使用Python标准库math模块计算阶乘
    
    Args:
        n: 非负整数
        
    Returns:
        n的阶乘
    """
    import math
    if not isinstance(n, int):
        raise TypeError("输入必须是整数")
    if n < 0:
        raise ValueError("阶乘未对负数定义")
    return math.factorial(n)


def compare_methods(n: int) -> None:
    """
    比较三种方法的性能和结果
    
    Args:
        n: 测试的数字
    """
    import time
    
    print(f"\n{'='*50}")
    print(f"计算 {n}! 的比较")
    print(f"{'='*50}")
    
    # 迭代方法
    start = time.perf_counter()
    result_iter = factorial_iterative(n)
    time_iter = time.perf_counter() - start
    print(f"\n迭代方法:")
    print(f"  结果: {result_iter}")
    print(f"  耗时: {time_iter:.6f} 秒")
    
    # 递归方法
    factorial_recursive.cache_clear()  # 清除缓存
    start = time.perf_counter()
    result_recur = factorial_recursive(n)
    time_recur = time.perf_counter() - start
    print(f"\n递归方法:")
    print(f"  结果: {result_recur}")
    print(f"  耗时: {time_recur:.6f} 秒")
    
    # math模块方法
    start = time.perf_counter()
    result_math = factorial_math(n)
    time_math = time.perf_counter() - start
    print(f"\nMath模块方法:")
    print(f"  结果: {result_math}")
    print(f"  耗时: {time_math:.6f} 秒")
    
    # 验证结果一致性
    assert result_iter == result_recur == result_math, "结果不一致!"
    print(f"\n✓ 所有方法结果一致")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='阶乘计算器 - 支持迭代、递归和math模块三种方法'
    )
    parser.add_argument(
        'number', 
        type=int, 
        nargs='?', 
        help='要计算阶乘的数字'
    )
    parser.add_argument(
        '-m', '--method', 
        choices=['iterative', 'recursive', 'math', 'all'],
        default='iterative',
        help='计算方法 (默认: iterative)'
    )
    parser.add_argument(
        '-c', '--compare',
        action='store_true',
        help='比较所有方法的性能'
    )
    parser.add_argument(
        '-t', '--test',
        action='store_true',
        help='运行测试示例'
    )
    
    args = parser.parse_args()
    
    if args.test:
        print("运行测试示例...")
        test_cases = [0, 1, 5, 10, 20]
        for n in test_cases:
            result = factorial_iterative(n)
            print(f"{n}! = {result}")
        return
    
    if args.compare:
        if args.number is None:
            args.number = 50
        compare_methods(args.number)
        return
    
    if args.number is None:
        # 交互模式
        print("阶乘计算器")
        print("输入 'quit' 退出")
        print("-" * 30)
        while True:
            try:
                user_input = input("\n请输入一个非负整数: ").strip()
                if user_input.lower() == 'quit':
                    break
                n = int(user_input)
                if args.method == 'iterative':
                    result = factorial_iterative(n)
                elif args.method == 'recursive':
                    result = factorial_recursive(n)
                else:
                    result = factorial_math(n)
                print(f"{n}! = {result}")
            except ValueError as e:
                print(f"错误: {e}")
            except OverflowError as e:
                print(f"错误: {e}")
            except KeyboardInterrupt:
                print("\n再见!")
                break
    else:
        # 直接计算
        try:
            if args.method == 'iterative':
                result = factorial_iterative(args.number)
            elif args.method == 'recursive':
                result = factorial_recursive(args.number)
            elif args.method == 'math':
                result = factorial_math(args.number)
            else:  # all
                compare_methods(args.number)
                return
            print(f"{args.number}! = {result}")
        except Exception as e:
            print(f"错误: {e}")
            sys.exit(1)


if __name__ == "__main__":
    main()
