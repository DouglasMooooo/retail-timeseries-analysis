"""
LSTM 深度学习基线：Rossmann 销售预测

本脚本演示如何使用 LSTM (Long Short-Term Memory) 神经网络预测时间序列。
相比传统统计方法（ARIMA/Prophet），LSTM 优势：
  - 自动学习特征，无需手工设计
  - 能捕捉复杂的非线性模式
  - 善于处理长期依赖关系

缺点：
  - 需要更多数据和计算资源
  - 超参数调优复杂
  - 结果难以解释（黑箱模型）

依赖：tensorflow >= 2.7.0, scikit-learn, pandas, numpy, matplotlib
"""

from pathlib import Path
import sys
import warnings

import pandas as pd
import numpy as np

# 尝试导入 TensorFlow；若失败则提示安装
try:
    import tensorflow as tf
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import LSTM, Dense, Dropout
    from tensorflow.keras.optimizers import Adam
    from tensorflow.keras.callbacks import EarlyStopping
except ImportError:
    print('错误：未安装 TensorFlow。请先运行：')
    print('  pip install tensorflow')
    sys.exit(1)

from sklearn.preprocessing import MinMaxScaler
import matplotlib.pyplot as plt

warnings.filterwarnings('ignore')

BASE = Path(__file__).resolve().parents[1]
OUT_DIR = BASE / 'outputs'
MODELS_DIR = BASE / 'models'
MODELS_DIR.mkdir(exist_ok=True)
OUT_DIR.mkdir(exist_ok=True)


def create_sequences(data, lookback=30):
    """
    将时间序列转换为监督学习格式。
    
    输入：
        data: 一维时间序列数组
        lookback: 历史窗口大小（天数）
    
    输出：
        (X, y) 元组
        - X: 形状 (n_samples, lookback, 1)，每行是 lookback 天的历史数据
        - y: 形状 (n_samples,)，下一个预测的目标值
    
    例子（lookback=3）：
        原始序列: [1, 2, 3, 4, 5, 6]
        X: [[1,2,3], [2,3,4], [3,4,5]]
        y: [4, 5, 6]
    """
    X, y = [], []
    for i in range(len(data) - lookback):
        X.append(data[i:i+lookback])
        y.append(data[i+lookback])
    return np.array(X).reshape(-1, lookback, 1), np.array(y)


def build_lstm_model(lookback=30, units=64, learning_rate=0.001):
    """
    构建 LSTM 序列预测模型。
    
    模型架构：
        Input: (lookback, 1) shape
          ↓
        LSTM (64 个隐单元，激活函数='relu')
          - 处理时间序列依赖
          - 输出维度降到 (None, 64)
          ↓
        Dropout (0.2)
          - 随机丢弃 20% 的单元，防过拟合
          ↓
        Dense (32)
          - 全连接层，压缩到 32 维
          ↓
        Dense (1)
          - 输出层，单个标量值（预测销售额）
    
    参数：
        lookback: 输入时间步长
        units: LSTM 隐层维度（64–128 较平衡）
        learning_rate: 优化器学习率
    
    损失函数：MSE (Mean Squared Error)
        - 适用于回归任务
        - 对异常值敏感（可考虑 Huber Loss）
    """
    model = Sequential([
        LSTM(units, activation='relu', input_shape=(lookback, 1), 
             return_sequences=False),
        Dropout(0.2),
        Dense(32, activation='relu'),
        Dense(1)
    ])
    
    optimizer = Adam(learning_rate=learning_rate)
    model.compile(optimizer=optimizer, loss='mse', metrics=['mae'])
    
    return model


def main():
    print('=' * 70)
    print('LSTM 时间序列预测演示 - Rossmann 日度销售')
    print('=' * 70)
    
    # 加载数据
    rossmann_csv = BASE / 'outputs' / 'sample_daily_sales.csv'
    if not rossmann_csv.exists():
        print(f'错误：找不到 {rossmann_csv}')
        print('请先运行 rossmann_analysis.py')
        sys.exit(1)
    
    print('\n[1] 加载数据...')
    df = pd.read_csv(rossmann_csv, parse_dates=['ds'])
    sales = df['y'].values.astype('float32')
    print(f'    ✓ 已加载 {len(sales)} 个数据点')
    print(f'    销售额范围: [{sales.min():.0f}, {sales.max():.0f}]')
    
    # 数据归一化（LSTM 对尺度敏感）
    print('\n[2] 数据归一化...')
    scaler = MinMaxScaler(feature_range=(0, 1))
    sales_scaled = scaler.fit_transform(sales.reshape(-1, 1)).flatten()
    print(f'    ✓ 已归一化到 [0, 1] 范围')
    
    # 创建序列
    lookback = 30  # 用过去 30 天预测下一天
    print(f'\n[3] 创建序列（lookback={lookback})...')
    X, y = create_sequences(sales_scaled, lookback=lookback)
    print(f'    ✓ 创建了 {len(X)} 个训练样本')
    print(f'    样本形状：X {X.shape}, y {y.shape}')
    
    # 训练/测试分割
    train_size = int(len(X) * 0.8)
    X_train, X_test = X[:train_size], X[train_size:]
    y_train, y_test = y[:train_size], y[train_size:]
    
    print(f'\n[4] 划分训练/测试集 (80/20 分割)...')
    print(f'    训练集: {len(X_train)} 样本')
    print(f'    测试集: {len(X_test)} 样本')
    
    # 构建模型
    print(f'\n[5] 构建 LSTM 模型...')
    model = build_lstm_model(lookback=lookback, units=64, learning_rate=0.001)
    print('    ✓ 模型构建完成')
    print(f'    模型参数总数: {model.count_params():,}')
    
    # 早停策略（防过拟合）
    early_stop = EarlyStopping(
        monitor='val_loss',
        patience=10,
        restore_best_weights=True,
        verbose=0
    )
    
    # 训练
    print(f'\n[6] 训练模型（50 epochs）...')
    print('    (这可能需要 1–3 分钟，取决于硬件)')
    
    history = model.fit(
        X_train, y_train,
        epochs=50,
        batch_size=16,
        validation_split=0.1,
        callbacks=[early_stop],
        verbose=0
    )
    
    print(f'    ✓ 训练完成 (实际 epochs: {len(history.history["loss"])})')
    
    # 评估
    print(f'\n[7] 评估模型性能...')
    train_loss = model.evaluate(X_train, y_train, verbose=0)
    test_loss = model.evaluate(X_test, y_test, verbose=0)
    
    print(f'    训练集 MAE: {train_loss[1]:.6f}')
    print(f'    测试集 MAE: {test_loss[1]:.6f}')
    
    # 预测
    print(f'\n[8] 生成预测...')
    y_train_pred = model.predict(X_train, verbose=0)
    y_test_pred = model.predict(X_test, verbose=0)
    
    # 反归一化（转回原始尺度）
    y_train_actual_unscaled = scaler.inverse_transform(y_train.reshape(-1, 1)).flatten()
    y_train_pred_unscaled = scaler.inverse_transform(y_train_pred).flatten()
    y_test_actual_unscaled = scaler.inverse_transform(y_test.reshape(-1, 1)).flatten()
    y_test_pred_unscaled = scaler.inverse_transform(y_test_pred).flatten()
    
    # 计算指标
    train_mae = np.mean(np.abs(y_train_actual_unscaled - y_train_pred_unscaled))
    test_mae = np.mean(np.abs(y_test_actual_unscaled - y_test_pred_unscaled))
    train_rmse = np.sqrt(np.mean((y_train_actual_unscaled - y_train_pred_unscaled) ** 2))
    test_rmse = np.sqrt(np.mean((y_test_actual_unscaled - y_test_pred_unscaled) ** 2))
    
    print(f'    ✓ 预测完成')
    print(f'\n    原始尺度指标：')
    print(f'      训练集 MAE:  {train_mae:,.0f}')
    print(f'      测试集 MAE:  {test_mae:,.0f}')
    print(f'      训练集 RMSE: {train_rmse:,.0f}')
    print(f'      测试集 RMSE: {test_rmse:,.0f}')
    
    # 绘制训练曲线
    print(f'\n[9] 绘制训练曲线...')
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # 损失曲线
    axes[0, 0].plot(history.history['loss'], label='Train Loss')
    axes[0, 0].plot(history.history['val_loss'], label='Val Loss')
    axes[0, 0].set_xlabel('Epoch')
    axes[0, 0].set_ylabel('Loss (MSE)')
    axes[0, 0].set_title('训练与验证损失')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # MAE 曲线
    axes[0, 1].plot(history.history['mae'], label='Train MAE')
    axes[0, 1].plot(history.history['val_mae'], label='Val MAE')
    axes[0, 1].set_xlabel('Epoch')
    axes[0, 1].set_ylabel('MAE')
    axes[0, 1].set_title('训练与验证 MAE')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # 训练集预测 vs 实际
    axes[1, 0].plot(y_train_actual_unscaled, label='Actual', linewidth=1.5)
    axes[1, 0].plot(y_train_pred_unscaled, label='Predicted', linewidth=1.5, alpha=0.7)
    axes[1, 0].set_xlabel('时间步')
    axes[1, 0].set_ylabel('销售额')
    axes[1, 0].set_title('训练集：预测 vs 实际')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # 测试集预测 vs 实际
    axes[1, 1].plot(y_test_actual_unscaled, label='Actual', linewidth=1.5)
    axes[1, 1].plot(y_test_pred_unscaled, label='Predicted', linewidth=1.5, alpha=0.7)
    axes[1, 1].set_xlabel('时间步')
    axes[1, 1].set_ylabel('销售额')
    axes[1, 1].set_title('测试集：预测 vs 实际')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    out_png = OUT_DIR / 'lstm_training_results.png'
    plt.savefig(out_png, dpi=150, bbox_inches='tight')
    print(f'    ✓ 已保存图表到: {out_png}')
    
    # 保存模型
    print(f'\n[10] 保存模型...')
    model_path = MODELS_DIR / 'lstm_model.h5'
    model.save(model_path)
    print(f'    ✓ 已保存模型到: {model_path}')
    
    # 保存预测结果
    print(f'\n[11] 保存预测结果...')
    predictions_df = pd.DataFrame({
        'time_step': np.arange(len(y_test_actual_unscaled)),
        'actual': y_test_actual_unscaled,
        'predicted': y_test_pred_unscaled,
        'error': np.abs(y_test_actual_unscaled - y_test_pred_unscaled)
    })
    pred_csv = OUT_DIR / 'lstm_predictions.csv'
    predictions_df.to_csv(pred_csv, index=False)
    print(f'    ✓ 已保存预测到: {pred_csv}')
    
    # 总结
    print('\n' + '=' * 70)
    print('✓ LSTM 模型演示完成！')
    print('=' * 70)
    print(f'\n关键结果：')
    print(f'  - 测试集 MAE:  {test_mae:,.0f} (平均绝对误差)')
    print(f'  - 测试集 RMSE: {test_rmse:,.0f} (均方根误差)')
    print(f'  - 模型保存位置: {model_path}')
    print(f'  - 预测结果位置: {pred_csv}')
    print(f'  - 图表位置: {out_png}')
    print('\n提示：')
    print('  - 若要改进性能，可尝试调整 lookback、units、learning_rate')
    print('  - 可添加额外特征（如日期特征、假日标记）')
    print('  - 对数据做 differencing 可能改进稳定性')


if __name__ == '__main__':
    main()
