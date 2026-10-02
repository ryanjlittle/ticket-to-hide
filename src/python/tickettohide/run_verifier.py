import argparse
import time

from tls13.tls_common import *
from tls13.tls_server import ServerID
from tls13.tls13_spec import NamedGroup

from tickettohide.verifier import Verifier
from tickettohide.prover_crypto import DEFAULT_PROVER_CLIENT_OPTIONS


def main():
    parser = argparse.ArgumentParser(description="Runs the verifier program")

    parser.add_argument("servers", help="File containing a list of server hostnames and ports")
    parser.add_argument("-prover_host", nargs="?", default="127.0.0.1", help="Prover hostname")
    parser.add_argument("-main_port", nargs="?", type=int, default=8000, help="Port for high-level communication with prover")
    parser.add_argument("-mpc_port", nargs="?", type=int, default=8001, help="Port for communicating with prover for MPC computations")
    parser.add_argument("-mlkem", "--mlkem", action="store_true", help="Use X25519MLKEM768 key exchange (default: X25519)")
    parser.add_argument("-rseed", nargs="?", type=int, default=None, help="Random number generator seed")

    args = parser.parse_args()
    group = NamedGroup.X25519MLKEM768 if args.mlkem else NamedGroup.X25519
    options = DEFAULT_PROVER_CLIENT_OPTIONS.replace(kex_groups=[group], kex_shares=[group])

    server_ids = []
    with open(args.servers, "r") as f:
        for line in f:
            hostname, port = line.strip().split(':')
            server_ids.append(ServerID(hostname, int(port)))


    with Verifier(server_ids, args.prover_host, args.main_port, args.mpc_port, options=options, rseed=args.rseed) as verifier:
        verifier.run()

if __name__ == '__main__':
    main()