# Christianity museum

The ground work, the design and the prototype of `christianity.islam.museum`: **Side by Side, a museum of Christianity**, a sister
of [islam.museum](https://islam.museum).

**State:** step 1, the design. There is no public site yet.

- The churches are set beside each other, each in its own words. The museum speaks in a neutral voice and prefers none.
- Every record names its source and the source's licence. Original books, PDFs, page images and pictures are not kept here.
- AI agents built this. No person has checked the texts, the names or the pictures.
- The parts that the four museums of religions share are in [religions-engine](https://github.com/amado2k5/religions-engine).

## See the prototype

`religions-engine` must stand beside this folder. Then:

```bash
node prototype/build.mjs && node prototype/serve.mjs
```

and open <http://localhost:4101/>. It needs Node only, and asks no other host for anything. The pictures are outside git;
`prototype/content/pictures.json` lists each with its holder, address and licence. Without the folder the pages show the words that
describe them.

## Read

| | |
|---|---|
| The idea | [docs/engineering/01-concept.md](docs/engineering/01-concept.md) |
| Seven visitors | [02-journeys.md](docs/engineering/02-journeys.md) |
| Pages and addresses | [03-structure.md](docs/engineering/03-structure.md) |
| Colours, typefaces, shapes | [04-design-system.md](docs/engineering/04-design-system.md) and [site/design.json](site/design.json) |
| Hard subjects | [05-editorial-frames.md](docs/engineering/05-editorial-frames.md) |
| Names and care | [06-names-and-care.md](docs/engineering/06-names-and-care.md) |
| The sources, their terms and the gaps | [08-sources.md](docs/engineering/08-sources.md) |
| Decisions | [decisions.md](docs/engineering/decisions.md) |

Every placeholder of the prototype, page by page: [07-placeholders.md](docs/engineering/07-placeholders.md).
