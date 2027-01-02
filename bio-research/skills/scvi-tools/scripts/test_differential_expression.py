from types import SimpleNamespace
import pandas as pd

from differential_expression import run_de_analysis


class _FakeModel:
    def differential_expression(self, groupby, group1, group2=None):
        data = {
            "T cells": pd.DataFrame(
                {"lfc_mean": [0.5, 2.3, 1.4], "is_de_fdr_0.05": [False, True, True]},
                index=["GENE_A", "GENE_B", "GENE_C"],
            ),
            "B cells": pd.DataFrame(
                {"lfc_mean": [3.1, 0.2, 1.8], "is_de_fdr_0.05": [True, False, True]},
                index=["GENE_D", "GENE_E", "GENE_F"],
            ),
        }
        return data[group1].copy()


def test_run_de_analysis_n_genes_preserves_gene_index_and_group_column():
    adata = SimpleNamespace(obs=pd.DataFrame({"leiden": ["T cells", "B cells"]}))
    res = run_de_analysis(_FakeModel(), adata, groupby="leiden", n_genes=2)

    assert "group" in res.columns
    b_rows = res[res["group"] == "B cells"]
    t_rows = res[res["group"] == "T cells"]
    assert list(b_rows.index) == ["GENE_D", "GENE_F"]
    assert list(t_rows.index) == ["GENE_B", "GENE_C"]
