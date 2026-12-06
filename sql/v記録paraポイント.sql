IF OBJECT_ID('[dbo].v記録paraポイント', 'V') IS NOT NULL
	DROP VIEW v記録paraポイント
GO

CREATE  VIEW v記録paraポイント AS
SELECT
    r.*,
    
    K.A as A,
    K.B as B,
    K.C as C,

    FLOOR(   K.A * EXP(　-EXP(  K.B - (K.C / r.タイム秒) ) ) ) AS paraポイント

FROM v記録 r
inner join プログラム p on r.大会番号= p.大会番号
　　　　　　　　　　　and r.競技番号= p.競技番号
left JOIN ポイント係数 K
    ON p.距離コード = K.距離コード
   AND p.種目コード = K.種目コード
   AND r.クラス名称 = K.クラス名称
   AND p.性別コード = K.性別コード
   and r.大会番号 = K.大会番号
