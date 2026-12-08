import os

crab = """
from CRABClient.UserUtilities import config
config = config()

config.General.requestName = '{name}'
config.General.workArea = '2024_NANOAOD/{name}'
config.General.transferOutputs = True
config.General.transferLogs = False

config.JobType.pluginName = 'Analysis'
config.JobType.psetName = 'nanotron/NANOProducer/test/produceNANO.py'
# config.JobType.maxMemoryMB = '2500'
config.JobType.pyCfgParams = ['year=2024', 'isData=True']

config.Data.inputDataset = '{dataset}'
config.Data.splitting = 'FileBased'
config.Data.unitsPerJob = 1
NJOBS = 100000
config.Data.totalUnits = config.Data.unitsPerJob * NJOBS
config.Data.inputDBS = 'global'
config.Data.publishDBS = 'phys03'

config.Data.outLFNDirBase = '/store/user/tafoyava/samples/nanotron/'
config.Data.publication = True
config.Data.outputDatasetTag = 'nanotron-v15_2024__{tag}'

config.Site.storageSite = 'T2_US_UCSD'

config.Site.blacklist = ['T2_US_MIT','T1_RU_JINR']
# N.B. whitelisting and CMS_ALLOW_OVERFLOW=False also limit to which servers we have access to. If a server storing one of the samples is not explicitly mentioned, the processing will ignore it and run only over those explicitly accessible
#config.Site.whitelist = ['T2_US_UCSD','T2_US_Wisconsin','T2_US_Florida', 'T2_BE_IIHE', 'T2_IT_Rome', 'T2_US_Nebraska', 'T1_UK_RAL',]
#config.section_("Debug")
#config.Debug.extraJDL = ['My.CMS_ALLOW_OVERFLOW=False']
"""

datasets = {
  #"ParkingSingleMuon0_1": "/ParkingSingleMuon0/Run2024C-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon0_2": "/ParkingSingleMuon0/Run2024D-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon0_3": "/ParkingSingleMuon0/Run2024E-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon0_4": "/ParkingSingleMuon0/Run2024F-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon0_5": "/ParkingSingleMuon0/Run2024G-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon0_6": "/ParkingSingleMuon0/Run2024H-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon0_7": "/ParkingSingleMuon0/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon0_8": "/ParkingSingleMuon0/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingSingleMuon1_1": "/ParkingSingleMuon1/Run2024C-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon1_2": "/ParkingSingleMuon1/Run2024D-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon1_3": "/ParkingSingleMuon1/Run2024F-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon1_4": "/ParkingSingleMuon1/Run2024G-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon1_5": "/ParkingSingleMuon1/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon1_6": "/ParkingSingleMuon1/Run2024I-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon1_7": "/ParkingSingleMuon1/Run2024I-MINIv6NANOv15_v2-v3/MINIAOD",
  "ParkingSingleMuon10_1": "/ParkingSingleMuon10/Run2024G-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon10_2": "/ParkingSingleMuon10/Run2024H-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon10_3": "/ParkingSingleMuon10/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon10_4": "/ParkingSingleMuon10/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingSingleMuon11_1": "/ParkingSingleMuon11/Run2024G-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon11_2": "/ParkingSingleMuon11/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon11_3": "/ParkingSingleMuon11/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon11_4": "/ParkingSingleMuon11/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingSingleMuon2_1": "/ParkingSingleMuon2/Run2024C-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon2_2": "/ParkingSingleMuon2/Run2024E-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon2_3": "/ParkingSingleMuon2/Run2024F-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon2_4": "/ParkingSingleMuon2/Run2024G-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon2_5": "/ParkingSingleMuon2/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon2_6": "/ParkingSingleMuon2/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon2_7": "/ParkingSingleMuon2/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingSingleMuon3_1": "/ParkingSingleMuon3/Run2024C-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon3_2": "/ParkingSingleMuon3/Run2024E-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon3_3": "/ParkingSingleMuon3/Run2024F-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon3_4": "/ParkingSingleMuon3/Run2024G-MINIv6NANOv15-v2/MINIAOD",
  "ParkingSingleMuon3_5": "/ParkingSingleMuon3/Run2024H-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon3_6": "/ParkingSingleMuon3/Run2024I-MINIv6NANOv15-v2/MINIAOD",
  "ParkingSingleMuon3_7": "/ParkingSingleMuon3/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingSingleMuon4_1": "/ParkingSingleMuon4/Run2024C-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon4_2": "/ParkingSingleMuon4/Run2024D-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon4_3": "/ParkingSingleMuon4/Run2024E-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon4_4": "/ParkingSingleMuon4/Run2024F-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon4_5": "/ParkingSingleMuon4/Run2024G-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon4_6": "/ParkingSingleMuon4/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon4_7": "/ParkingSingleMuon4/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon4_8": "/ParkingSingleMuon4/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingSingleMuon5_1": "/ParkingSingleMuon5/Run2024D-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon5_2": "/ParkingSingleMuon5/Run2024E-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon5_3": "/ParkingSingleMuon5/Run2024F-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon5_4": "/ParkingSingleMuon5/Run2024G-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon5_5": "/ParkingSingleMuon5/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon5_6": "/ParkingSingleMuon5/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon5_7": "/ParkingSingleMuon5/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingSingleMuon6_1": "/ParkingSingleMuon6/Run2024C-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon6_2": "/ParkingSingleMuon6/Run2024D-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon6_3": "/ParkingSingleMuon6/Run2024E-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon6_4": "/ParkingSingleMuon6/Run2024F-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon6_5": "/ParkingSingleMuon6/Run2024G-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon6_6": "/ParkingSingleMuon6/Run2024H-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon6_7": "/ParkingSingleMuon6/Run2024I-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon6_8": "/ParkingSingleMuon6/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingSingleMuon7_1": "/ParkingSingleMuon7/Run2024E-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon7_2": "/ParkingSingleMuon7/Run2024F-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon7_3": "/ParkingSingleMuon7/Run2024G-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon7_4": "/ParkingSingleMuon7/Run2024H-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon7_5": "/ParkingSingleMuon7/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon7_6": "/ParkingSingleMuon7/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingSingleMuon8_1": "/ParkingSingleMuon8/Run2024G-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon8_2": "/ParkingSingleMuon8/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon8_3": "/ParkingSingleMuon8/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon8_4": "/ParkingSingleMuon8/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingSingleMuon9_1": "/ParkingSingleMuon9/Run2024G-MINIv6NANOv15-v4/MINIAOD",
  "ParkingSingleMuon9_2": "/ParkingSingleMuon9/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingSingleMuon9_3": "/ParkingSingleMuon9/Run2024I-MINIv6NANOv15-v1/MINIAOD",
  "ParkingSingleMuon9_4": "/ParkingSingleMuon9/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  #"ParkingDoubleMuonLowMass0_1": "/ParkingDoubleMuonLowMass0/Run2024C-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass0_2": "/ParkingDoubleMuonLowMass0/Run2024D-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass0_3": "/ParkingDoubleMuonLowMass0/Run2024F-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass0_4": "/ParkingDoubleMuonLowMass0/Run2024G-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass0_5": "/ParkingDoubleMuonLowMass0/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass0_6": "/ParkingDoubleMuonLowMass0/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass0_7": "/ParkingDoubleMuonLowMass0/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingDoubleMuonLowMass1_1": "/ParkingDoubleMuonLowMass1/Run2024C-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass1_2": "/ParkingDoubleMuonLowMass1/Run2024D-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass1_3": "/ParkingDoubleMuonLowMass1/Run2024E-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass1_4": "/ParkingDoubleMuonLowMass1/Run2024F-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass1_5": "/ParkingDoubleMuonLowMass1/Run2024G-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass1_6": "/ParkingDoubleMuonLowMass1/Run2024H-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass1_7": "/ParkingDoubleMuonLowMass1/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass1_8": "/ParkingDoubleMuonLowMass1/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingDoubleMuonLowMass2_1": "/ParkingDoubleMuonLowMass2/Run2024C-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass2_2": "/ParkingDoubleMuonLowMass2/Run2024E-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass2_3": "/ParkingDoubleMuonLowMass2/Run2024F-MINIv6NANOv15-v2/MINIAOD",
  "ParkingDoubleMuonLowMass2_4": "/ParkingDoubleMuonLowMass2/Run2024G-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass2_5": "/ParkingDoubleMuonLowMass2/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass2_6": "/ParkingDoubleMuonLowMass2/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass2_7": "/ParkingDoubleMuonLowMass2/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingDoubleMuonLowMass3_1": "/ParkingDoubleMuonLowMass3/Run2024C-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass3_2": "/ParkingDoubleMuonLowMass3/Run2024D-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass3_3": "/ParkingDoubleMuonLowMass3/Run2024F-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass3_4": "/ParkingDoubleMuonLowMass3/Run2024G-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass3_5": "/ParkingDoubleMuonLowMass3/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass3_6": "/ParkingDoubleMuonLowMass3/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass3_7": "/ParkingDoubleMuonLowMass3/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingDoubleMuonLowMass4_1": "/ParkingDoubleMuonLowMass4/Run2024C-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass4_2": "/ParkingDoubleMuonLowMass4/Run2024D-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass4_3": "/ParkingDoubleMuonLowMass4/Run2024E-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass4_4": "/ParkingDoubleMuonLowMass4/Run2024F-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass4_5": "/ParkingDoubleMuonLowMass4/Run2024G-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass4_6": "/ParkingDoubleMuonLowMass4/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass4_7": "/ParkingDoubleMuonLowMass4/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass4_8": "/ParkingDoubleMuonLowMass4/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingDoubleMuonLowMass5_1": "/ParkingDoubleMuonLowMass5/Run2024D-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass5_2": "/ParkingDoubleMuonLowMass5/Run2024F-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass5_3": "/ParkingDoubleMuonLowMass5/Run2024G-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass5_4": "/ParkingDoubleMuonLowMass5/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass5_5": "/ParkingDoubleMuonLowMass5/Run2024I-MINIv6NANOv15-v2/MINIAOD",
  "ParkingDoubleMuonLowMass5_6": "/ParkingDoubleMuonLowMass5/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingDoubleMuonLowMass6_1": "/ParkingDoubleMuonLowMass6/Run2024C-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass6_2": "/ParkingDoubleMuonLowMass6/Run2024D-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass6_3": "/ParkingDoubleMuonLowMass6/Run2024E-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass6_4": "/ParkingDoubleMuonLowMass6/Run2024F-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass6_5": "/ParkingDoubleMuonLowMass6/Run2024G-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass6_6": "/ParkingDoubleMuonLowMass6/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass6_7": "/ParkingDoubleMuonLowMass6/Run2024I-MINIv6NANOv15-v2/MINIAOD",
  "ParkingDoubleMuonLowMass6_8": "/ParkingDoubleMuonLowMass6/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD",
  "ParkingDoubleMuonLowMass7_1": "/ParkingDoubleMuonLowMass7/Run2024E-MINIv6NANOv15-v1/MINIAOD",
  "ParkingDoubleMuonLowMass7_2": "/ParkingDoubleMuonLowMass7/Run2024F-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass7_3": "/ParkingDoubleMuonLowMass7/Run2024G-MINIv6NANOv15-v4/MINIAOD",
  "ParkingDoubleMuonLowMass7_4": "/ParkingDoubleMuonLowMass7/Run2024H-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass7_5": "/ParkingDoubleMuonLowMass7/Run2024I-MINIv6NANOv15-v3/MINIAOD",
  "ParkingDoubleMuonLowMass7_6": "/ParkingDoubleMuonLowMass7/Run2024I-MINIv6NANOv15_v2-v2/MINIAOD"
}

for name, dataset in datasets.items():
    if os.path.exists(f"2024_NANOAOD/{name}/crab_{name}"):
        continue
    #os.system(cmnd.format(name=name))
    pretag=dataset.split("/")[2]
    tag="from_" + pretag

    with open("2024_NANOAOD/crab_submit_%s.py" % name, "w+") as f:
        f.write(crab.format(name=name, dataset=dataset, tag=tag))
    os.system("CRAB_USE_MYPROXY=0 crab submit 2024_NANOAOD/crab_submit_%s.py" % name)
