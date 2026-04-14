from fermipy.gtanalysis import GTAnalysis
gta = GTAnalysis('fermiconfig15years.yaml',logging={'verbosity' : 3})
gta.setup()

gta.compute_psf(overwrite=True) # this creates the psf kernel
gta.compute_drm(edisp_bins=0, overwrite=True) # this creates the energy dispersion matrix
# DO NOT CHANGE edisp_bins here, it will be redefined by Gammapy later on