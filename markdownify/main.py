#!/usr/bin/env python

import argparse
import sys

from markdownify import markdownify, ATX, ATX_CLOSED, UNDERLINED, \
    SPACES, BACKSLASH, ASTERISK, UNDERSCORE


def main(argv=sys.argv[1:]):
    """Convert HTML to Markdown from command line"""
    parser = argparse.ArgumentParser(description='Convert HTML to Markdown')
    parser.add_argument('input', nargs='?', type=argparse.FileType('r'),
                       default=sys.stdin, help='Input HTML file (default: stdin)')
    parser.add_argument('--heading-style', choices=[ATX, ATX_CLOSED, UNDERLINED],
                       default=ATX, help='Heading style (default: ATX)')
    parser.add_argument('--escape', choices=[BACKSLASH, ASTERISK, UNDERSCORE],
                       default=BACKSLASH, help='Escape character (default: backslash)')
    parser.add_argument('--spaces', type=int, default=SPACES,
                       help='Number of spaces for indentation (default: 4)')
    
    args = parser.parse_args(argv)
    html = args.input.read()
    md = markdownify(
        html,
        heading_style=args.heading_style,
        escape=args.escape,
        spaces=args.spaces
    )
    print(md)


if __name__ == '__main__':
    main()
