IF object_id('[dbo].ポイント係数', N'U') IS NULL
create table ポイント係数
(
    大会番号 smallint NOT NULL,
    距離コード smallint NOT NULL,
    種目コード smallint NOT NULL,
    クラス名称 nvarchar(6) NOT NULL,
    性別コード smallint NOT NULL,
    A smallint NOT NULL,
    B decimal(10,6) NOT NULL,
    C decimal(12,6) NOT NULL,
    PRIMARY KEY (大会番号, 距離コード, 種目コード, クラス名称,性別コード)
);
GO



