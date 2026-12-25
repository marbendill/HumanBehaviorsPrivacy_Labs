"""The same count and sum in OpenDP, a library made for this job."""
import opendp.prelude as dp

from riders import minutes

dp.enable_features("contrib")    # allow parts not yet fully vetted
riders = dp.vector_domain(dp.atom_domain(T=int)), dp.symmetric_distance()

bars = (riders >> dp.t.then_find_bin(edges=[60, 90])     # under, in, over
        >> dp.t.then_count_by_categories([0, 1, 2], null_category=False)
        >> dp.m.then_laplace(scale=1.0))
total = (riders >> dp.t.then_clamp((0, 600)) >> dp.t.then_sum()
         >> dp.m.then_laplace(scale=600.0))
print("three bars:", bars(minutes), "  epsilon", bars.map(d_in=1))
print("total:     ", total(minutes), "  epsilon", total.map(d_in=1))
try:
    riders >> dp.t.then_sum()                    # no clipping
except dp.OpenDPException as error:
    print("no clipping:", error.message)
