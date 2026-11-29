#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
Find duplicated files in specified directories.

Files are grouped by size first, only files with the same size are hashed (in
chunks, so that large files don't need to be loaded into memory), and files
with the same hash are finally compared byte by byte before they are reported
as duplicated.
'''

import argparse
import filecmp
import hashlib
import sys
from pathlib import Path
from collections import defaultdict


CHUNK_SIZE = 1024 * 1024

g_is_recursive = False
g_is_verbose = False
g_show_single_file = False


def parse_arguments():
    # Parse arguments
    parser = argparse.ArgumentParser(description='Find duplicated files.')
    parser.add_argument("-d", "--directory", action="append",
                        help="Specify directory. This option can be used multiple times.")
    parser.add_argument("-r", "--recursive", action="store_true", help="Recursive all sub-directories.")
    parser.add_argument("-s", "--show_single_file", action="store_true", help="Show not duplicated files.")
    parser.add_argument("-v", "--verbose", action="store_true", help="Print debug traces")
    args = parser.parse_args()

    global g_is_recursive
    global g_is_verbose
    global g_show_single_file
    g_is_recursive = args.recursive
    g_is_verbose = args.verbose
    g_show_single_file = args.show_single_file

    # -d, --directory
    path_list = []
    if args.directory:
        for path in args.directory:
            path_obj = Path(path)
            if not path_obj.is_dir():
                print("WARNING: skip '%s', it's not a directory" % path, file=sys.stderr)
                continue
            path_str = path_obj.resolve()
            if path_str not in path_list:
                path_list.append(path_str)
    else:
        path_list.append(Path().absolute())

    return path_list


def scan_path(start_path):
    curr_path = Path(start_path).resolve()

    file_list = []
    sub_dir_list = []

    try:
        items = list(curr_path.iterdir())
    except OSError as e:
        print("WARNING: cannot read directory '%s': %s" % (curr_path, e), file=sys.stderr)
        return file_list

    for item in items:
        if item.name.startswith('.'):
            continue
        if item.is_symlink():
            continue
        if item.is_file():
            file_list.append(item)
        elif item.is_dir() and g_is_recursive:
            sub_dir_list.append(item)

    for sub_dir in sub_dir_list:
        file_list.extend(scan_path(sub_dir))

    return file_list


def group_by_size(file_list):
    size_file_dict = defaultdict(list)
    for file in file_list:
        try:
            size_file_dict[file.stat().st_size].append(file)
        except OSError as e:
            print("WARNING: cannot stat '%s': %s" % (file, e), file=sys.stderr)
    return size_file_dict


def calc_hash(file):
    sha = hashlib.sha256()
    with open(file, 'rb') as fp:
        for chunk in iter(lambda: fp.read(CHUNK_SIZE), b''):
            sha.update(chunk)
    return sha.hexdigest()


def split_by_content(file_list):
    '''Split files with the same hash into groups of byte-by-byte identical files.'''
    groups = []
    for file in file_list:
        for group in groups:
            if filecmp.cmp(group[0], file, shallow=False):
                group.append(file)
                break
        else:
            groups.append([file])
    return groups


def find_duplicates(file_list):
    '''Return (duplicated, single): lists of (hash, [files]).'''
    duplicated = []
    single = []

    for size, same_size_files in group_by_size(file_list).items():
        if len(same_size_files) == 1:
            # Not need to calculate the hash of a file with unique size
            single.append(("size=%d" % size, same_size_files))
            continue

        hash_file_dict = defaultdict(list)
        for file in same_size_files:
            try:
                digest = calc_hash(file)
            except OSError as e:
                print("WARNING: cannot read '%s': %s" % (file, e), file=sys.stderr)
                continue
            hash_file_dict[digest].append(file)
            if g_is_verbose:
                print(digest, file)

        for digest, files in hash_file_dict.items():
            if len(files) == 1:
                single.append((digest, files))
                continue
            for group in split_by_content(files):
                if len(group) > 1:
                    duplicated.append((digest, group))
                else:
                    single.append((digest, group))

    return duplicated, single


if __name__ == "__main__":
    path_list = parse_arguments()

    if g_is_verbose:
        print("\npath_list:")
        for path in path_list:
            print(path)

    file_list = []
    for path in path_list:
        for file in scan_path(path):
            # The same file may be reached from overlapped directories
            if file not in file_list:
                file_list.append(file)

    if g_is_verbose:
        print("\nfile_list:")
        for file in file_list:
            print(file)
        print("\nhash per file:")

    duplicated, single = find_duplicates(file_list)

    print("\nDuplicated files:\n")
    for digest, files in duplicated:
        print(digest)
        for file in files:
            print(file)
        print()

    if g_show_single_file:
        print("Not duplicated files:\n")
        for digest, files in single:
            print(digest)
            for file in files:
                print(file)
            print()
