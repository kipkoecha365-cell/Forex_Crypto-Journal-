
USE forex_crypto_journal;

CREATE TABLE accounts (
    account_id INT AUTO_INCREMENT PRIMARY KEY,
    account_name VARCHAR(100) NOT NULL,
    broker VARCHAR(100),
    account_type ENUM('DEMO', 'LIVE') NOT NULL,
    initial_balance DECIMAL(20,8) NOT NULL,
    currency CHAR(3) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE assets (
    asset_id INT AUTO_INCREMENT PRIMARY KEY,
    symbol VARCHAR(30) NOT NULL,
    asset_name VARCHAR(100) NOT NULL,
    market_type ENUM('FOREX', 'CRYPTO') NOT NULL,
    base_currency VARCHAR(10) NOT NULL,
    quote_currency VARCHAR(10) NOT NULL,
    UNIQUE KEY unique_asset (symbol, market_type)
);


CREATE TABLE instrument_specs (
    spec_id INT AUTO_INCREMENT PRIMARY KEY,
    asset_id INT NOT NULL,
    contract_size DECIMAL(24,10) NOT NULL,
    tick_value DECIMAL(24,10) NOT NULL,
    quantity_unit VARCHAR(30) NOT NULL,
    valid_from DATE NOT NULL,
    FOREIGN KEY (asset_id) REFERENCES assets(asset_id),
    UNIQUE KEY unique_asset_spec_date (asset_id, valid_from)
);

CREATE TABLE strategies (
    strategy_id INT AUTO_INCREMENT PRIMARY KEY,
    strategy_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE trading_sessions (
    session_id INT AUTO_INCREMENT PRIMARY KEY,
    session_name VARCHAR(50) NOT NULL UNIQUE,
    description TEXT
);

CREATE TABLE trades (
    trade_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    account_id INT NOT NULL,
    asset_id INT NOT NULL,
    strategy_id INT,
    session_id INT,
    direction ENUM('BUY', 'SELL') NOT NULL,
    status ENUM('OPEN', 'CLOSED', 'CANCELLED') NOT NULL DEFAULT 'OPEN',
    entry_price DECIMAL(24,10) NOT NULL,
    exit_price DECIMAL(24,10) DEFAULT NULL,
    quantity DECIMAL(24,10) NOT NULL,
    stop_loss DECIMAL(24,10),
    take_profit DECIMAL(24,10),
    entry_time DATETIME NOT NULL,
    exit_time DATETIME,
    gross_pnl DECIMAL(24,10) DEFAULT 0,
    fees DECIMAL(24,8) DEFAULT 0,
    swap_funding DECIMAL(24,8) DEFAULT 0,
    net_pnl DECIMAL(24,8) DEFAULT 0,
    account_currency CHAR(3) NOT NULL,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (account_id) REFERENCES accounts(account_id),
    FOREIGN KEY (asset_id) REFERENCES assets(asset_id),
    FOREIGN KEY (strategy_id) REFERENCES strategies(strategy_id),
    FOREIGN KEY (session_id) REFERENCES trading_sessions(session_id),
    INDEX idx_trade_entry_time (entry_time),
    INDEX idx_trade_status (status),
    INDEX idx_trade_account (account_id)
);

CREATE TABLE trade_journal (
    journal_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    trade_id BIGINT NOT NULL UNIQUE,
    entry_reason TEXT,
    exit_reason TEXT,
    market_conditions TEXT,
    lessons_learned TEXT,
    FOREIGN KEY (trade_id) REFERENCES trades(trade_id)
);

CREATE TABLE risk_records (
    risk_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    trade_id BIGINT NOT NULL UNIQUE,
    risk_amount DECIMAL(24,8) NOT NULL,
    risk_percentage DECIMAL(12,6) NOT NULL,
    planned_reward DECIMAL(24,8),
    reward_risk_ratio DECIMAL(12,6),
    planned_position_size DECIMAL(24,10),
    FOREIGN KEY (trade_id) REFERENCES trades(trade_id)
);

CREATE TABLE psychology_records (
    psychology_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    trade_id BIGINT NOT NULL UNIQUE,
    emotional_state VARCHAR(100),
    discipline_rating TINYINT,
    mistake TEXT,
    improvement_notes TEXT,
    FOREIGN KEY (trade_id) REFERENCES trades(trade_id),
    CHECK (discipline_rating IS NULL OR discipline_rating BETWEEN 1 AND 10)

);

CREATE TABLE trade_tags (
    tag_id INT AUTO_INCREMENT PRIMARY KEY,
    tag_name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE trade_tag_assignments (
    trade_id BIGINT NOT NULL,
    tag_id INT NOT NULL,
    PRIMARY KEY (trade_id, tag_id),
    FOREIGN KEY (trade_id) REFERENCES trades(trade_id),
    FOREIGN KEY (tag_id) REFERENCES trade_tags(tag_id)
);

CREATE TABLE cash_transactions (
    transaction_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    account_id INT NOT NULL,
    transaction_type ENUM('DEPOSIT', 'WITHDRAWAL') NOT NULL,
    amount DECIMAL(20,8) NOT NULL,
    transaction_date DATETIME NOT NULL,
    description VARCHAR(255),
    FOREIGN KEY (account_id) REFERENCES accounts(account_id),
    CHECK (amount > 0),
    INDEX idx_cash_account_date (account_id, transaction_date)

);
