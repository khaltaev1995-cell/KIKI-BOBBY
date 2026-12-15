from pathlib import Path
from scooter.assemble import assemble

BUILD=Path('build/office')
CUTS=Path('office/chapters')
MASTER=Path('Kiki_Bobby_Office_Day.mp4')

if __name__=='__main__':
    assemble(BUILD,CUTS,MASTER,count=8,prefix='office')
