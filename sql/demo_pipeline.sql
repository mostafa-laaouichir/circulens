-- Illustrative SQL Server staging workflow for the synthetic demonstration.
-- This script is not executed by the public PBIP. Requires SQL Server 2017+.
-- Set the data folder through sqlcmd: -v DataFolder="C:\Demo\data"
-- Run in a dedicated demo database. Tables are created only when absent.
IF SCHEMA_ID('demo') IS NULL EXEC('CREATE SCHEMA demo');
GO
IF OBJECT_ID('demo.ActivityRaw','U') IS NULL
CREATE TABLE demo.ActivityRaw (
    [date_piece] nvarchar(250) NULL,
    [date_ramassage] nvarchar(250) NULL,
    [type_piece] nvarchar(250) NULL,
    [comptabilisation] nvarchar(250) NULL,
    [code_societe] nvarchar(250) NULL,
    [num_piece] nvarchar(250) NULL,
    [code_agence] nvarchar(250) NULL,
    [agence] nvarchar(250) NULL,
    [code_client] nvarchar(250) NULL,
    [client] nvarchar(250) NULL,
    [type_facturation] nvarchar(250) NULL,
    [type_produit] nvarchar(250) NULL,
    [titre_parent] nvarchar(250) NULL,
    [code_produit] nvarchar(250) NULL,
    [libelleProduit] nvarchar(250) NULL,
    [num_edition] nvarchar(250) NULL,
    [fourni] nvarchar(250) NULL,
    [invendu] nvarchar(250) NULL,
    [prix_unitaire] nvarchar(250) NULL,
    [montant_brut] nvarchar(250) NULL,
    [montant_net] nvarchar(250) NULL,
    [remise_vente] nvarchar(250) NULL,
    [TITRE] nvarchar(250) NULL,
    [Segment] nvarchar(250) NULL,
    [Modern_trade] nvarchar(250) NULL,
    [REGION] nvarchar(250) NULL,
    [VENTES] nvarchar(250) NULL,
    [ORIGINE] nvarchar(250) NULL,
    [Mois_Num] nvarchar(250) NULL,
    [STATUT_CLIENT] nvarchar(250) NULL
);
GO
-- BULK INSERT automates ingestion after the source files have been extracted.
-- The SQL Server service account needs read access to this local demo folder.
BULK INSERT demo.ActivityRaw
FROM '$(DataFolder)\SAHAFA.csv'
WITH (FORMAT='CSV', FIRSTROW=2, FIELDQUOTE='"', CODEPAGE='65001', ROWTERMINATOR='0x0a', TABLOCK);
GO
IF OBJECT_ID('demo.PublicationRaw','U') IS NULL
CREATE TABLE demo.PublicationRaw (
    TITRE nvarchar(250), CODE_TITRE nvarchar(250), TITRE_2 nvarchar(250),
    CATEGORIE nvarchar(250), ORIGINE nvarchar(250)
);
GO
BULK INSERT demo.PublicationRaw
FROM '$(DataFolder)\TABLE DE CORRESPONDANCE V2.csv'
WITH (FORMAT='CSV', FIRSTROW=2, FIELDQUOTE='"', CODEPAGE='65001', ROWTERMINATOR='0x0a', TABLOCK);
GO
-- Normalize strings, explicitly convert dates and numbers, and join reference data.
-- Invalid numeric/date values remain NULL for review instead of silently becoming 0.
CREATE OR ALTER VIEW demo.CleanActivity AS
SELECT
    TRY_CONVERT(date, NULLIF(TRIM(a.date_piece),''), 23) AS ActivityDate,
    NULLIF(TRIM(a.num_piece),'') AS InvoiceNumber,
    NULLIF(TRIM(a.code_client),'') AS CustomerKey,
    NULLIF(TRIM(a.client),'') AS CustomerName,
    NULLIF(TRIM(a.agence),'') AS Agency,
    p.Publication,
    p.Category,
    p.Origin,
    TRY_CONVERT(int, NULLIF(TRIM(a.fourni),'')) AS CopiesSupplied,
    TRY_CONVERT(int, NULLIF(TRIM(a.invendu),'')) AS UnsoldCopies,
    TRY_CONVERT(decimal(18,2), NULLIF(TRIM(a.montant_net),'')) AS NetRevenue
FROM demo.ActivityRaw AS a
INNER JOIN (
    SELECT DISTINCT TRIM(TITRE_2) AS Publication,
           TRIM(CATEGORIE) AS Category, TRIM(ORIGINE) AS Origin
    FROM demo.PublicationRaw
) AS p ON TRIM(a.TITRE)=p.Publication;
GO
-- Reconcile both rejected/missing joins and aggregate totals before loading BI.
SELECT COUNT_BIG(*) AS LoadedRows FROM demo.ActivityRaw;
SELECT COUNT_BIG(*) AS CleanRows, SUM(NetRevenue) AS NetRevenue FROM demo.CleanActivity;
