# coding=UTF-8
"""The accounting classification of a short position, replacing the release's R_DER_SHRT_PSTN_ACCNTNG_CLSSFCTN.

The release's rule gives 3 for a short position under national GAAP and 2 under IFRS: the codes of trading and
held-for-trading financial ASSETS. A short position is a liability, and one held for trading (IFRS 9 BA.7 (b)), so it
is classified 33 (nGAAP trading financial liabilities) and 23 (IFRS financial liabilities held for trading), the
codes the short positions' FINREP cells select.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage


class LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN(models.Model):

    @property
    @lineage(dependencies={'LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP'})
    def SHRT_PSTN_ACCNTNG_CLSSFCTN(self):
        # 6: short position under national GAAP; 5: short position under IFRS
        if self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '6':
            return '33'
        elif self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '5':
            return '23'
        else:
            return None
