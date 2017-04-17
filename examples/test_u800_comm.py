from pycomm.ab_comm.u800 import Driver as u800Driver
import logging

from time import sleep


if __name__ == '__main__':

    logging.basicConfig(
        filename="ClxDriver.log",
        format="%(levelname)-10s %(asctime)s %(message)s",
        level=logging.DEBUG
    )
    c = u800Driver()

    print c['port']
    print c.__version__


    if c.open('10.20.158.3'):
        while 1:
            try:
                print(c.read_tag('cmd_run'))
                print(c.write_tag('cfg_SPMTarget', 1.35, 'REAL'))
                print(c.read_tag('cfg_SPMTarget'))
                sleep(1)
            except Exception as e:
                err = c.get_status()
                c.close()
                print err
                pass
        c.close()
