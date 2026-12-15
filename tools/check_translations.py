"""Validate Persian contribution sources without bundling or manually loading them."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import argparse
import ast
import gettext
import io
import json
import re
import struct

SLUG='aivandis-sales-chatbox-for-aida'


def read_po(path):
    result={}
    current={}
    field=None
    for line in path.read_text(encoding='utf-8-sig').splitlines()+['']:
        if not line.strip():
            if 'msgid' in current and 'msgstr' in current:
                if current['msgid'] in result:
                    raise ValueError(f'Duplicate original in {path.name}: {current["msgid"]}')
                result[current['msgid']]=current['msgstr']
            current={};field=None
        elif line.startswith(('msgid ','msgstr ')):
            field,value=line.split(' ',1)
            current[field]=ast.literal_eval(value)
        elif line.startswith('"') and field:
            current[field]+=ast.literal_eval(line)
        elif line.startswith(('msgctxt ','msgid_plural ','msgstr[')):
            raise ValueError(f'Update translation validation for contextual/plural entries in {path.name}')
    return result


class Tags(HTMLParser):
    def __init__(self):
        super().__init__();self.tags=[];self.stack=[]

    def handle_starttag(self,tag,attrs):
        self.tags.append(('start',tag))
        if tag not in {'br','hr','img','input','meta','link'}:self.stack.append(tag)

    def handle_endtag(self,tag):
        self.tags.append(('end',tag))
        if not self.stack or self.stack.pop()!=tag:raise ValueError('Unbalanced directory HTML')


def compile_mo(catalog):
    keys=sorted(catalog)
    originals=[key.encode('utf-8') for key in keys]
    values=[catalog[key].encode('utf-8') for key in keys]
    count=len(keys);offset=28+16*count
    original_table=[];value_table=[]
    for item in originals:original_table.append((len(item),offset));offset+=len(item)+1
    for item in values:value_table.append((len(item),offset));offset+=len(item)+1
    data=struct.pack('<7I',0x950412de,0,count,28,28+8*count,0,0)
    data+=b''.join(struct.pack('<2I',*pair) for pair in original_table+value_table)
    return data+b'\0'.join(originals)+b'\0'+b'\0'.join(values)+b'\0'


def validate(root,mo_output=None):
    main=(root/f'{SLUG}.php').read_text(encoding='utf-8')
    version=re.search(r'^ \* Version:\s+(\S+)',main,re.M).group(1)
    runtime=read_po(root/f'languages/{SLUG}-fa_IR.po')
    directory=read_po(root/'languages/wordpress-readme-fa_IR.po')
    literals=r'''('(?:\\.|[^'\\])*'|"(?:\\.|[^"\\])*")'''
    call=re.compile(r'\b(?:__|esc_html__|esc_attr__|_e|esc_html_e|esc_attr_e)\s*\(\s*'+literals+r'\s*,\s*'+literals,re.S)
    required=set()
    sources=[root/f'{SLUG}.php',*sorted((root/'admin').rglob('*.php')),*sorted((root/'includes').rglob('*.php'))]
    for path in sources:
        source=path.read_text(encoding='utf-8')
        for match in call.finditer(source):
            original,domain=map(ast.literal_eval,match.groups())
            if domain!=SLUG:raise ValueError(f'Unexpected gettext domain in {path}')
            required.add(original)
    runtime_count=len(required)
    for header in ['Plugin Name','Description','Author','Author URI','Plugin URI']:
        required.add(re.search(r'^ \* '+re.escape(header)+r':\s+(.+)$',main,re.M).group(1).strip())
    missing=[key for key in sorted(required) if not runtime.get(key)]
    if missing:raise ValueError(f'Missing Persian plugin translations: {missing}')
    for label,catalog in [('plugin',runtime),('directory',directory)]:
        if 'Language: fa_IR\n' not in catalog.get('',''):raise ValueError(f'{label} locale must be fa_IR')
        for original,translated in catalog.items():
            if not original:continue
            if not translated:raise ValueError(f'Empty {label} translation: {original}')
            if Counter(re.findall(r'%(?:\d+\$)?[sdf]',original))!=Counter(re.findall(r'%(?:\d+\$)?[sdf]',translated)):
                raise ValueError(f'Changed placeholders: {original}')
            if original.startswith('https://') and original==translated:continue
            if not re.search('[\u0600-\u06ff]',translated):raise ValueError(f'Persian text missing: {original}')
    if runtime.get('Aivandis Sales Chatbox for Aida')!='چت‌باکس فروش آیدا':raise ValueError('Persian brand name changed')
    for original,translated in directory.items():
        if not original:continue
        source_tags=Tags();source_tags.feed(original)
        target_tags=Tags();target_tags.feed(translated)
        if target_tags.stack or Counter(source_tags.tags)!=Counter(target_tags.tags):
            raise ValueError(f'Changed directory markup: {original}')
        pattern=r'https?://[^\s"<>]+'
        if Counter(re.findall(pattern,original))!=Counter(re.findall(pattern,translated)):
            raise ValueError(f'Changed directory URLs: {original}')
    compiled=compile_mo(runtime)
    loaded=gettext.GNUTranslations(io.BytesIO(compiled))
    if any(loaded.gettext(key)!=runtime[key] for key in required):raise ValueError('Gettext binary roundtrip failed')
    if mo_output:
        mo_output.parent.mkdir(parents=True,exist_ok=True);mo_output.write_bytes(compiled)
    report={'version':version,'runtime_gettext_strings':runtime_count,'official_plugin_strings':len(required),
            'directory_strings':len(directory)-1,'coverage_percent':100,'gettext_roundtrip':True,
            'directory_markup_and_urls':True}
    print(json.dumps(report))
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--compile-mo',type=Path,help='Optional external language-pack preview; never included in the plugin ZIP')
    args=parser.parse_args()
    validate(args.root,args.compile_mo)
