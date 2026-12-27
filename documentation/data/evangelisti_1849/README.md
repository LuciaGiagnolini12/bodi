# Fondo Evangelisti – sample graph (folder "1849")

This repository contains a sample of the knowledge graph that describes the born-digital archive of the writer Valerio Evangelisti (Fondo Evangelisti). The graph uses the Born-Digital Ontology (BoDi 1.0.1, `http://w3id.org/bodi#`), which extends Records in Contexts (RiC-O 1.1).

The sample covers a single folder of the main hard disk, `/Documenti/1849`. It holds 45 RTF files, which are the drafts of the chapters of the novel *1849. I guerrieri della libertà*, together with an index and two planning documents. It also includes the custody chain of the main hard disk on which the folder is stored. It is the folder of the worked example in the article:

> [authors], "Born-Digital Ontology (BoDi): Extending Records in Contexts for the representation of born-digital archives", *Applied Ontology*, [year]. [DOI]

**Permission.** [TO BE COMPLETED: statement of permission from the Associazione Valerio Evangelisti – Il Sol dell'Avvenire.]

## Files

| File | Content |
|---|---|
| `evangelisti_1849.ttl` | The sample graph in Turtle (20,010 triples) |
| `queries/*.rq` | The SPARQL queries used to extract it |
| `competency_questions/cq01–cq11.rq` | The competency questions of the article, as SPARQL queries |
| `competency_questions/run_cq.py` | A script that runs them on an RDF file or a SPARQL endpoint (`python run_cq.py ../evangelisti_1849.ttl`) |

## Contents

| Entity | Class | Number |
|---|---|---|
| Folder "1849" | `rico:RecordSet` | 1 |
| Files | `rico:Record` | 45 |
| Instantiations (folder and files) | `rico:Instantiation` | 46 |
| Instantiations of the main hard disk (processed copy and two earlier stages) | `rico:Instantiation` | 3 |
| Derivations between them | `rico:DerivationRelation` | 2 |
| Storage locations and media | `premis:StorageLocation`, `premis:StorageMedium` | 3, 3 |
| SHA-256 digests | `premis:Fixity` | 45 |
| Extracted metadata values | `bodi:TechnicalMetadata` | 1,969 |
| Metadata types | `bodi:TechnicalMetadataType` | 44 |
| Generated descriptions | `bodi:TechnicalDescription` | 45 |
| Extraction, generation and digest calculation activities | `rico:Activity` | 224 |
| Processing times | `rico:Extent` | 91 |
| Software stacks, software, components | `bodi:SoftwareStack`, `bodi:Software`, `bodi:SoftwareComponent` | 3, 4, 4 |

Creation dates of the files, derived from embedded metadata, range from 2018-09-04 to 2019-06-20.

### Processing

Metadata were extracted on 2025-08-06 with three software stacks: the Python `os` module (CPython 3.12.3), ExifTool 12.76 and Apache Tika 3.2.1. The 45 descriptions were generated on 2025-10-19 with a locally run language model (Llama 3.2). Each extracted value and each description is linked to the activity that produced it, to the software that performed the activity and to the archivist who supervised it. All descriptions are marked as not yet validated (`bodi:hasHumanValidation false`).

## How the sample was extracted

The sample was extracted from the ResearchSpace SPARQL endpoint of the project with the queries in `queries/`. Each query starts from the folder IRI `http://ficlit.unibo.it/ArchivioEvangelisti/RS1_RS1_RS4_RS1` and excludes records marked with `bodi:redactedInformation "yes"`; none of the 45 records is marked. For entities shared with the rest of the archive, namely works, dates, metadata types, software and persons, only descriptive properties (labels, types, values) were extracted. Their links to entities outside the folder are not included. The results were merged into a single Turtle file. One value of `bodi:hasDocumentation` given as an IRI in the source graph was rewritten as an `xsd:anyURI` literal, as required by the range of the property. The alignment between the creation-date types of Apache Tika (`dcterms:created`) and ExifTool (`CreateDate`), recorded in the source graph with `owl:sameAs`, was added (1 triple). In the source graph, each digest is linked to the hash algorithm with `rico:hasCreator`, whose domain (instantiations and record resources) does not include digests. In the sample, each digest is instead generated (`bodi:generatedBy`) by a digest calculation activity performed by the algorithm (`rico:isOrWasPerformedBy`), as described by the model: the 45 `rico:hasCreator` triples were replaced by 45 activities (270 triples). The date of the calculation is not recorded in the source graph. The custody chain of the main hard disk (38 triples) was taken from the named graph `chain_of_custody`, where it was recorded manually by the archivist, together with the link between the instantiation of the parent folder and that of the disk (1 triple). In the source graph the derivations are dated with `rico:occurredAtDate`, whose domain is `rico:Event`; in the sample they are dated with `rico:relationHasDate`, which RiC-O 1.1 provides for relations. In the source graph an activity is linked to the file it processed only through the values it generated; in the sample, each of the 224 activities is linked to its file with `bodi:processed` and its inverse `bodi:processedBy` (448 triples), so that a file remains reachable from an activity that produced no value. The versions of the three software, recorded in the source graph with `bodi:hasVersion`, are given with `premis:version`, which BoDi reuses (3 triples). No other change was made.

## Notes for users

**References outside the sample.** 89 links point to entities that are not included:
- 87 `bodi:hasSameHashCodeAs` links connect files to bit-identical copies in other folders of the archive. 44 of the 45 files have at least one such copy.
- 2 links point to the parent folder (`RS1_RS1_RS4`) and to its instantiation. The latter is in turn linked to the instantiation of the main hard disk, which is included with its custody chain.

**Anonymised values.** The pipeline replaces the values of three metadata types with the placeholder `Anonymized information`: `FileName` (ExifTool, 45 files), `Company` (ExifTool, 42 files) and `extended-properties:Company` (Apache Tika, 40 files). The file names are nevertheless available in the record titles and paths, which are not anonymised.

**Paths.** The ExifTool `Directory` values give the absolute path of the working copy on the processing server (`/media/sdb1/…`). The path of each file on the original disk is given by `prov:atLocation`. The values extracted by the Python `os` module (`st_uid`, `st_ino`, `st_dev` and similar) describe the working copy at the time of extraction.

**Missing Apache Tika output.** Two files (`RS1_RS1_RS4_RS1_R17`, `RS1_RS1_RS4_RS1_R23`) have no Apache Tika activity and no Tika values, and their records have no creation date. Processing times are recorded only for the Python `os` and ExifTool activities.

**Known issues in the source graph.** The sample reproduces the source graph as it is, including the following issues:
- The software components of the Apache Tika stack (`software_comp_0006`, `0009`, `0012`) each carry several labels naming different Tika parsers. The stack label (`Apache Tika, DefaultParser, RTFParser`) gives the parsers actually used.
- 43 instantiations carry the value `rico:type "FileSconosciuti"`. The format of the files is given by the extracted metadata (`FileType: RTF`, `MIMEType: text/rtf`).
- The IRIs of identifiers and digests contain a double slash (`ArchivioEvangelisti//…`).

## Licence

The BoDi ontology is released under CC BY 4.0.
