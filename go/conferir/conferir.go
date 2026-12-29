// Compila e roda os exemplos de Go da apostila, e compara com o resultado escrito depois do //.
//
// Quem o chama é o conferir.py da raiz: conferir.py go [capítulos] [--erros].
//
// Confere, dentro de cada seção:
//
//	2 + 2              // 4              uma linha que é só uma expressão, e a nota é o valor. Um texto vem entre aspas
//	fmt.Println("oi")  // oi             o que foi mostrado na tela
//	x := 2.5           // tipo: float64  o tipo da variável
//	lista[9]           // panic          o programa precisa cair, com a mensagem que vier depois de "panic: "
//	c <- 1             // deadlock       o Go precisa encerrar o programa, com todas as goroutines paradas
//	var n int = "oi"   // não compila    precisa ser recusada pelo compilador, com um erro nesta linha
//	string(n)          // o vet avisa    precisa compilar, e o go vet reclamar desta linha
//
// e a saída inteira, quando ela vem em comentários depois de uma linha em branco. O comentário "// digitado: Ana" é o que
// a pessoa digita. Os outros comentários aparecem no fim, para ninguém achar que foram conferidos.
//
// Os blocos de uma seção formam um programa só, um dentro do outro, e assim podem repetir nomes de variáveis.
package main

import (
	"context"
	"fmt"
	"go/ast"
	"go/parser"
	"go/scanner"
	"go/token"
	"os"
	"os/exec"
	"path/filepath"
	"regexp"
	"slices"
	"strconv"
	"strings"
	"sync"
	"time"
)

const aoMesmoTempo = 4

// Os pacotes que os exemplos usam sem escrever o import.
var pacotes = map[string]string{
	"atomic": "sync/atomic", "bufio": "bufio", "cmp": "cmp", "errors": "errors", "fmt": "fmt", "fs": "io/fs", "io": "io", "json": "encoding/json",
	"maps": "maps", "math": "math", "os": "os", "slices": "slices", "strconv": "strconv", "strings": "strings", "sync": "sync", "time": "time",
	"utf8": "unicode/utf8",
}

const apoio = `package main

import "fmt"

func conferirFim(n int) { fmt.Printf("\x01%d\x02", n) }

func conferirValor(valores ...any) {
	fmt.Print("\x03")
	for i, v := range valores {
		if i > 0 {
			fmt.Print(" ")
		}
		if s, ok := v.(string); ok {
			fmt.Printf("%q", s)
		} else {
			fmt.Print(v)
		}
	}
	fmt.Print("\x04")
}

func conferirTipo(v any) { fmt.Printf("\x03tipo: %T\x04", v) }

func conferirQueda(f func()) {
	defer func() {
		if r := recover(); r != nil {
			fmt.Printf("\x03panic: %v\x04", r)
		}
	}()
	f()
}
`

type unidade struct {
	inicio, fim int // linhas do arquivo
	codigo      string
	notas       map[int]string
	saida       []string
	especie     string // import, fora, expressão, comando
	nomes       []string
	marca       string // não compila, deadlock, o vet avisa ou panic
	linhaMarca  int
	bloco       int
}

// nota é a que vale para a unidade inteira: a da última linha.
func (u *unidade) nota() string { return u.notas[u.fim] }

type programa struct {
	capitulo, secao string
	unidades        []*unidade
	inteiro         string // um exemplo com package e main é usado como está
	digitado        []string
	comuns          []string
	problemas       []string
	recados         []string
	certos          int
	recusas         int
}

func (p *programa) problema(linha int, formato string, args ...any) {
	p.problemas = append(p.problemas, fmt.Sprintf("linha %d: ", linha)+fmt.Sprintf(formato, args...))
}

type simbolo struct {
	linha int
	tok   token.Token
	lit   string
}

func simbolos(codigo string) []simbolo {
	arquivos := token.NewFileSet()
	arquivo := arquivos.AddFile("", arquivos.Base(), len(codigo))
	var s scanner.Scanner
	s.Init(arquivo, []byte(codigo), func(token.Position, string) {}, scanner.ScanComments)
	var lista []simbolo
	for {
		pos, tok, lit := s.Scan()
		if tok == token.EOF {
			return lista
		}
		lista = append(lista, simbolo{arquivo.Line(pos), tok, lit})
	}
}

// unidades separa um bloco em comandos e definições. primeira é a linha do arquivo em que ele começa.
func unidades(p *programa, linhas []string, primeira, bloco int) {
	lista := simbolos(strings.Join(linhas, "\n") + "\n")
	var novas []*unidade
	fundo, inicio := 0, 0
	for _, s := range lista {
		if s.tok == token.COMMENT {
			continue
		}
		if inicio == 0 {
			inicio = s.linha
		}
		switch s.tok {
		case token.LPAREN, token.LBRACE, token.LBRACK:
			fundo++
		case token.RPAREN, token.RBRACE, token.RBRACK:
			fundo--
		case token.SEMICOLON:
			if s.lit == "\n" && fundo <= 0 {
				novas = append(novas, &unidade{inicio: inicio, fim: s.linha, notas: map[int]string{}, bloco: bloco})
				inicio, fundo = 0, 0
			}
		}
	}
	if inicio != 0 {
		novas = append(novas, &unidade{inicio: inicio, fim: len(linhas), notas: map[int]string{}, bloco: bloco})
	}
	limpas := slices.Clone(linhas)
	for _, s := range lista {
		if s.tok != token.COMMENT || !strings.HasPrefix(s.lit, "//") {
			continue
		}
		texto := strings.TrimPrefix(strings.TrimPrefix(s.lit, "//"), " ")
		dona := slices.IndexFunc(novas, func(u *unidade) bool { return u.inicio <= s.linha && s.linha <= u.fim })
		if dona >= 0 {
			novas[dona].notas[s.linha] = strings.TrimSpace(texto)
			limpas[s.linha-1] = strings.TrimRight(strings.TrimSuffix(strings.TrimRight(linhas[s.linha-1], " "), strings.TrimRight(s.lit, " ")), " ")
			continue
		}
		if digitado, ok := strings.CutPrefix(texto, "digitado: "); ok {
			p.digitado = append(p.digitado, digitado)
			continue
		}
		// Uma saída inteira vem depois de um código e de uma linha em branco.
		antes := -1
		for i, u := range novas {
			if u.fim < s.linha {
				antes = i
			}
		}
		if antes >= 0 && s.linha > novas[antes].fim+1 && strings.TrimSpace(linhas[novas[antes].fim]) == "" {
			novas[antes].saida = append(novas[antes].saida, texto)
			continue
		}
		p.comuns = append(p.comuns, texto)
	}
	for _, u := range novas {
		u.codigo = strings.Join(limpas[u.inicio-1:u.fim], "\n")
		notas := map[int]string{}
		for l, n := range u.notas {
			notas[l+primeira-1] = n
		}
		u.notas = notas
		u.inicio += primeira - 1
		u.fim += primeira - 1
		classificar(u)
		for l, n := range u.notas {
			for _, m := range []string{"não compila", "deadlock", "o vet avisa", "panic"} {
				if n == m || (m == "panic" && strings.HasPrefix(n, "panic: ")) {
					u.marca, u.linhaMarca = m, l
				}
			}
		}
		p.unidades = append(p.unidades, u)
	}
}

var definicao = regexp.MustCompile(`^(type\b|func\s+(\([^)]*\)\s*)?\w+)`)

func classificar(u *unidade) {
	switch {
	case strings.HasPrefix(u.codigo, "import"):
		u.especie = "import"
	case definicao.MatchString(u.codigo):
		u.especie = "fora"
	default:
		if _, err := parser.ParseExpr(u.codigo); err == nil {
			u.especie = "expressão"
			return
		}
		u.especie = "comando"
		arquivo, err := parser.ParseFile(token.NewFileSet(), "", "package p\nfunc f() {\n"+u.codigo+"\n}", 0)
		if err != nil {
			return
		}
		nome := func(e ast.Expr) {
			if i, ok := e.(*ast.Ident); ok && i.Name != "_" {
				u.nomes = append(u.nomes, i.Name)
			}
		}
		for _, c := range arquivo.Decls[0].(*ast.FuncDecl).Body.List {
			switch c := c.(type) {
			case *ast.AssignStmt:
				if c.Tok == token.DEFINE {
					for _, e := range c.Lhs {
						nome(e)
					}
				}
			case *ast.DeclStmt:
				for _, s := range c.Decl.(*ast.GenDecl).Specs {
					if v, ok := s.(*ast.ValueSpec); ok {
						for _, i := range v.Names {
							nome(i)
						}
					}
				}
			}
		}
	}
}

func usa(codigo, nome string) bool {
	return slices.ContainsFunc(simbolos(codigo), func(s simbolo) bool { return s.tok == token.IDENT && s.lit == nome })
}

func ehChamada(codigo, prefixo string) bool {
	e, err := parser.ParseExpr(codigo)
	if err != nil {
		return false
	}
	_, ok := e.(*ast.CallExpr)
	return ok && strings.HasPrefix(codigo, prefixo)
}

// fonte escreve o programa de uma seção. Com ate, ele para nela, que entra sem nenhum preparo.
func (p *programa) fonte(ate *unidade) string {
	if p.inteiro != "" {
		return p.inteiro
	}
	var fora, dentro strings.Builder
	usados := map[string]bool{}
	linha := func(b *strings.Builder, u *unidade) { fmt.Fprintf(b, "//line %s.md:%d\n", p.capitulo, u.inicio) }
	acaba := func(u *unidade) {
		for i, v := range p.unidades {
			if v == u {
				fmt.Fprintf(&dentro, "conferirFim(%d)\n", i)
			}
		}
	}
	importados := ""
	incluir := func(u *unidade) {
		if u.especie == "import" {
			if u == ate {
				importados += fmt.Sprintf("//line %s.md:%d\n%s\n", p.capitulo, u.inicio, u.codigo)
			}
			return
		}
		lista := simbolos(u.codigo)
		for i := range lista[:max(0, len(lista)-1)] {
			if lista[i].tok == token.IDENT && lista[i+1].tok == token.PERIOD && (i == 0 || lista[i-1].tok != token.PERIOD) && pacotes[lista[i].lit] != "" {
				usados[lista[i].lit] = true
			}
		}
		// Uma variável ou constante que alguma função usa precisa ficar do lado de fora.
		externa := u.especie == "fora" || slices.ContainsFunc(u.nomes, func(n string) bool {
			return (strings.HasPrefix(u.codigo, "var") || strings.HasPrefix(u.codigo, "const")) &&
				slices.ContainsFunc(p.unidades, func(v *unidade) bool { return v.especie == "fora" && v.marca != "não compila" && usa(v.codigo, n) })
		})
		if externa {
			linha(&fora, u)
			fora.WriteString(u.codigo + "\n")
			return
		}
		escrever := func(formato string) {
			linha(&dentro, u)
			fmt.Fprintf(&dentro, formato+"\n", u.codigo)
		}
		nota := u.nota()
		switch {
		case u == ate && u.especie == "expressão" && u.marca == "não compila":
			escrever("conferirValor(%s)")
		case u == ate:
			escrever("%s")
		case u.marca == "panic" && (u.especie == "comando" || ehChamada(u.codigo, "")):
			escrever("conferirQueda(func() { %s })")
		case u.marca == "panic":
			escrever("conferirQueda(func() { _ = %s })")
		case u.marca == "o vet avisa" && u.especie == "expressão" && !ehChamada(u.codigo, "fmt."):
			escrever("_ = %s")
		case u.especie == "expressão" && nota != "" && u.marca == "" && !ehChamada(u.codigo, "fmt.Print"):
			escrever("conferirValor(%s)")
		default:
			escrever("%s")
			if len(u.nomes) > 0 && !strings.HasPrefix(u.codigo, "const") {
				fmt.Fprintf(&dentro, "%s = &%s\n", strings.TrimSuffix(strings.Repeat("_, ", len(u.nomes)), ", "), strings.Join(u.nomes, ", &"))
			}
			if strings.HasPrefix(nota, "tipo: ") && len(u.nomes) > 0 {
				fmt.Fprintf(&dentro, "conferirTipo(%s)\n", u.nomes[0])
			}
		}
		acaba(u)
	}
	bloco, abertos, passou := -1, 0, false
	for _, u := range p.unidades {
		if (u.marca == "não compila" || u.marca == "deadlock") && u != ate {
			continue
		}
		if passou && u.especie != "fora" {
			continue
		}
		if u.bloco != bloco && bloco >= 0 {
			dentro.WriteString("{\n")
			abertos++
		}
		bloco = u.bloco
		incluir(u)
		passou = passou || u == ate
	}
	var b strings.Builder
	b.WriteString("package main\n")
	b.WriteString(importados)
	for nome := range usados {
		fmt.Fprintf(&b, "import %q\n", pacotes[nome])
	}
	b.WriteString(fora.String())
	b.WriteString("//line sobra.go:1\nfunc main() {\n" + dentro.String() + strings.Repeat("}\n", abertos) + "}\n")
	return b.String()
}

func ler(arquivo string) ([]*programa, error) {
	texto, err := os.ReadFile(arquivo)
	if err != nil {
		return nil, err
	}
	capitulo := strings.TrimSuffix(filepath.Base(arquivo), ".md")
	var lista []*programa
	var atual *programa
	secao, bloco, primeira := "", []string{}, 0
	for i, l := range append(strings.Split(string(texto), "\n"), "fim") {
		if strings.HasPrefix(l, "    ") || (strings.TrimSpace(l) == "" && len(bloco) > 0) {
			if len(bloco) == 0 {
				primeira = i + 1
			}
			bloco = append(bloco, strings.TrimPrefix(l, "    "))
			continue
		}
		if len(bloco) > 0 {
			for strings.TrimSpace(bloco[len(bloco)-1]) == "" {
				bloco = bloco[:len(bloco)-1]
			}
			if inteiro := slices.ContainsFunc(bloco, func(l string) bool { return l == "package main" }); inteiro {
				p := &programa{capitulo: capitulo, secao: secao, inteiro: strings.Join(bloco, "\n") + "\n"}
				unidades(p, bloco, primeira, 0)
				lista = append(lista, p)
			} else {
				if atual == nil || atual.secao != secao {
					atual = &programa{capitulo: capitulo, secao: secao}
					lista = append(lista, atual)
				}
				unidades(atual, bloco, primeira, i)
			}
			bloco = nil
		}
		if strings.HasPrefix(l, "## ") {
			secao = strings.Fields(l)[1]
		}
	}
	return lista, nil
}

var mensagem = regexp.MustCompile(`(?:^|/)([pnd]\d+(?:_\d+)?)/[\w.]+:(\d+)(?::\d+)?: (.*)`)

type aviso struct {
	linha int
	texto string
}

// comandoGo roda o go em todos os programas de uma vez, e separa o que ele disse de cada um.
func comandoGo(pasta string, args ...string) map[string][]aviso {
	c := exec.Command("go", args...)
	c.Dir = pasta
	c.Env = append(os.Environ(), "LC_ALL=C.UTF-8", "GOFLAGS=")
	saida, _ := c.CombinedOutput()
	ditos, nome := map[string][]aviso{}, ""
	for _, l := range strings.Split(string(saida), "\n") {
		if m := mensagem.FindStringSubmatch(l); m != nil {
			n, _ := strconv.Atoi(m[2])
			nome = m[1]
			ditos[nome] = append(ditos[nome], aviso{n, m[3]})
		} else if strings.HasPrefix(l, "\t") && len(ditos[nome]) > 0 {
			ditos[nome][len(ditos[nome])-1].texto += "\n      " + strings.TrimSpace(l)
		}
	}
	if strings.Contains(string(saida), "expected 'package'") || strings.Contains(string(saida), "go: ") {
		// Um arquivo que o go nem conseguiu abrir faz com que ele não olhe nenhum dos outros.
		fmt.Println(string(saida))
		os.Exit(2)
	}
	return ditos
}

func rodar(programa string, digitado []string) (tela, erro string, fim error) {
	limite, cancelar := context.WithTimeout(context.Background(), 10*time.Second)
	defer cancelar()
	c := exec.CommandContext(limite, programa)
	c.Dir = filepath.Dir(programa)
	if len(digitado) > 0 {
		c.Stdin = strings.NewReader(strings.Join(digitado, "\n") + "\n")
	}
	var a, b strings.Builder
	c.Stdout, c.Stderr = &a, &b
	fim = c.Run()
	return a.String(), b.String(), fim
}

func separar(texto string) []string {
	linhas := strings.Split(strings.TrimRight(texto, "\n"), "\n")
	for i := range linhas {
		linhas[i] = strings.TrimRight(linhas[i], " \t")
	}
	return linhas
}

var (
	fimDaUnidade  = regexp.MustCompile("\x01(\\d+)\x02")
	valorMostrado = regexp.MustCompile("(?s)\x03(.*?)\x04")
	quaisquer     = []string{"declared and not used", "is not used", "used as value", "imported and not used"}
)

// comparar olha a tela de um programa que rodou.
func (p *programa) comparar(tela string) {
	if p.inteiro != "" {
		for _, u := range p.unidades {
			if len(u.saida) > 0 {
				p.certos++
				if obtido := separar(tela); !slices.Equal(obtido, u.saida) {
					p.problema(u.fim, "a saída inteira\n      escrito: %q\n      obtido:  %q", u.saida, obtido)
				}
			}
		}
		return
	}
	telas, valores := map[int]string{}, map[int]string{}
	onde := 0
	for _, m := range fimDaUnidade.FindAllStringSubmatchIndex(tela, -1) {
		n, _ := strconv.Atoi(tela[m[2]:m[3]])
		pedaco := tela[onde:m[0]]
		onde = m[1]
		if v := valorMostrado.FindStringSubmatch(pedaco); v != nil {
			valores[n] = v[1]
			pedaco = strings.Replace(pedaco, v[0], "", 1)
		}
		telas[n] = pedaco
	}
	acumulado, bloco := "", -1
	for i, u := range p.unidades {
		if u.bloco != bloco {
			acumulado, bloco = "", u.bloco
		}
		nota := u.nota()
		conferida := false
		comparar := func(obtido string) {
			p.certos++
			conferida = true
			if obtido != nota {
				p.problema(u.fim, "%s\n      escrito: %s\n      obtido:  %s", u.codigo, nota, obtido)
			}
		}
		switch {
		case u.marca == "não compila" || u.marca == "deadlock" || u.marca == "o vet avisa" || u.especie == "import":
			continue
		case u.marca == "panic":
			obtido := valores[i]
			if nota == "panic" && strings.HasPrefix(obtido, "panic: ") {
				p.recados = append(p.recados, fmt.Sprintf("%s\n      %s", u.codigo, obtido))
				obtido = "panic"
			}
			comparar(obtido)
		case strings.HasPrefix(nota, "tipo: "), u.especie == "expressão" && nota != "" && !ehChamada(u.codigo, "fmt.Print"):
			comparar(valores[i])
		case u.especie == "expressão" && nota != "":
			comparar(strings.TrimRight(telas[i], " \n"))
		case u.especie == "expressão" && !strings.Contains(u.codigo, "(") && !strings.HasPrefix(u.codigo, "<-"):
			p.problema(u.fim, "%s\n      é uma expressão sem resultado escrito", u.codigo)
		default:
			// Um Println dentro de um for ou de um if: o texto precisa estar no que saiu.
			for l := u.inicio; l <= u.fim; l++ {
				n, tem := u.notas[l]
				if !tem {
					continue
				}
				if strings.HasPrefix(strings.TrimSpace(strings.Split(u.codigo, "\n")[l-u.inicio]), "fmt.Print") {
					p.certos++
					if !slices.Contains(separar(telas[i]), n) {
						p.problema(l, "na tela não apareceu %q, e sim %q", n, telas[i])
					}
				} else {
					p.comuns = append(p.comuns, n)
				}
			}
		}
		if !conferida {
			acumulado += telas[i]
		}
		if len(u.saida) > 0 {
			p.certos++
			if obtido := separar(acumulado); !slices.Equal(obtido, u.saida) {
				p.problema(u.fim, "a saída inteira\n      escrito: %q\n      obtido:  %q", u.saida, obtido)
			}
			acumulado = ""
		}
	}
}

func deveCair(err error) {
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(2)
	}
}

func main() {
	mostrarErros := slices.Contains(os.Args, "--erros")
	so := slices.DeleteFunc(slices.Clone(os.Args[2:]), func(a string) bool { return a == "--erros" })
	arquivos, err := filepath.Glob(filepath.Join(os.Args[1], "*.md"))
	deveCair(err)
	var lista []*programa
	for _, a := range arquivos {
		if len(so) == 0 || slices.Contains(so, filepath.Base(a)[:2]) {
			daqui, err := ler(a)
			deveCair(err)
			lista = append(lista, daqui...)
		}
	}
	pasta, err := os.MkdirTemp("", "conferir-go-")
	deveCair(err)
	defer os.RemoveAll(pasta)
	deveCair(os.WriteFile(filepath.Join(pasta, "go.mod"), []byte("module apostila\n\ngo 1.27\n"), 0o644))
	escrever := func(nome, codigo string, comApoio bool) {
		deveCair(os.MkdirAll(filepath.Join(pasta, nome), 0o755))
		deveCair(os.WriteFile(filepath.Join(pasta, nome, "main.go"), []byte(codigo), 0o644))
		if comApoio {
			deveCair(os.WriteFile(filepath.Join(pasta, nome, "apoio.go"), []byte(apoio), 0o644))
		}
	}

	type caso struct {
		p    *programa
		u    *unidade
		nome string
	}
	var recusados, parados []caso
	juntos := []string{} // os que usam goroutines rodam também com o detector de corridas
	for i, p := range lista {
		nome := fmt.Sprintf("p%03d", i)
		escrever(nome, p.fonte(nil), p.inteiro == "")
		if codigo := p.fonte(nil); strings.Contains(codigo, "go func") || strings.Contains(codigo, ".Go(") {
			juntos = append(juntos, nome)
		}
		for j, u := range p.unidades {
			switch u.marca {
			case "não compila":
				c := caso{p, u, fmt.Sprintf("n%03d_%d", i, j)}
				escrever(c.nome, p.fonte(u), true)
				recusados = append(recusados, c)
			case "deadlock":
				c := caso{p, u, fmt.Sprintf("d%03d_%d", i, j)}
				escrever(c.nome, p.fonte(u), true)
				parados = append(parados, c)
			}
		}
	}

	var erros, avisos, recusas, corridas map[string][]aviso
	paralelo := "-p=" + strconv.Itoa(aoMesmoTempo)
	bin, binCorrida := filepath.Join(pasta, "bin")+"/", filepath.Join(pasta, "corrida")+"/"
	deveCair(os.MkdirAll(bin, 0o755))
	deveCair(os.MkdirAll(binCorrida, 0o755))
	alvos := []string{"build", paralelo, "-gcflags=-e", "-o", bin, "./p..."}
	if len(parados) > 0 {
		alvos = append(alvos, "./d...")
	}
	erros = comandoGo(pasta, alvos...)
	avisos = comandoGo(pasta, "vet", paralelo, "./p...")
	if len(recusados) > 0 {
		// Dois alvos bastam para o go só compilar, sem criar o programa.
		recusas = comandoGo(pasta, "build", paralelo, "-gcflags=-e", "./n...", "fmt")
	}
	if len(juntos) > 0 {
		args := []string{"build", paralelo, "-race", "-o", binCorrida}
		for _, j := range juntos {
			args = append(args, "./"+j)
		}
		corridas = comandoGo(pasta, args...)
	}

	vagas := make(chan bool, aoMesmoTempo)
	var espera sync.WaitGroup
	for i, p := range lista {
		espera.Go(func() {
			vagas <- true
			defer func() { <-vagas }()
			nome := fmt.Sprintf("p%03d", i)
			if ditos := erros[nome]; len(ditos) > 0 {
				for _, d := range ditos {
					p.problema(d.linha, "não compilou: %s", d.texto)
				}
				return
			}
			for _, u := range p.unidades {
				if u.marca == "o vet avisa" {
					p.certos++
					if !slices.ContainsFunc(avisos[nome], func(a aviso) bool { return a.linha == u.linhaMarca }) {
						p.problema(u.linhaMarca, "%s\n      o vet não disse nada", u.codigo)
					}
				}
			}
			for _, a := range avisos[nome] {
				p.recados = append(p.recados, fmt.Sprintf("linha %d: o vet diz: %s", a.linha, a.texto))
			}
			tela, erro, fim := rodar(bin+nome, p.digitado)
			if fim != nil {
				p.problema(0, "o programa caiu: %v\n      %s", fim, strings.ReplaceAll(erro, "\n", "\n      "))
			}
			p.comparar(tela)
			if slices.Contains(juntos, nome) {
				if len(corridas[nome]) > 0 {
					p.problema(0, "não compilou com o detector de corridas: %v", corridas[nome])
				}
				for range 5 {
					if _, erro, fim := rodar(binCorrida+nome, p.digitado); fim != nil {
						p.problema(0, "com o detector de corridas: %v\n%s", fim, erro)
						break
					}
				}
			}
		})
	}
	espera.Wait()
	for _, c := range recusados {
		c.p.recusas++
		ditos := recusas[c.nome]
		texto := func() string {
			t := ""
			for _, d := range ditos {
				t += fmt.Sprintf("\n      linha %d: %s", d.linha, d.texto)
			}
			return t
		}()
		c.p.recados = append(c.p.recados, fmt.Sprintf("linha %d: %s%s", c.u.linhaMarca, c.u.codigo, texto))
		aqui := func(a aviso) bool {
			// Uma quebra de linha que não devia estar ali é apontada na linha seguinte.
			if a.linha == c.u.linhaMarca+1 && strings.Contains(a.texto, "unexpected newline") {
				return true
			}
			return a.linha == c.u.linhaMarca || (c.u.linhaMarca == c.u.inicio && c.u.inicio <= a.linha && a.linha <= c.u.fim)
		}
		if !slices.ContainsFunc(ditos, aqui) {
			c.p.problema(c.u.linhaMarca, "%s\n      nenhum erro nesta linha%s", c.u.codigo, texto)
		} else if !slices.ContainsFunc(ditos, func(a aviso) bool {
			return aqui(a) && !slices.ContainsFunc(quaisquer, func(q string) bool { return strings.Contains(a.texto, q) })
		}) {
			fmt.Printf("seção %s: recusada só por falta de uso: %s%s\n", c.p.secao, c.u.codigo, texto)
		}
	}
	for _, c := range parados {
		c.p.certos++
		_, erro, _ := rodar(bin+c.nome, c.p.digitado)
		if !strings.Contains(erro, "all goroutines are asleep - deadlock!") {
			c.p.problema(c.u.linhaMarca, "%s\n      não parou em deadlock: %s", c.u.codigo, erro)
		}
	}

	certos, recusadas, ruins := 0, 0, 0
	for _, p := range lista {
		certos += p.certos
		recusadas += p.recusas
		ruins += len(p.problemas)
		for _, r := range p.recados {
			if mostrarErros || strings.Contains(r, "o vet diz") {
				fmt.Printf("seção %s: %s\n", p.secao, r)
			}
		}
		for _, q := range p.problemas {
			fmt.Printf("seção %s: PROBLEMA: %s\n", p.secao, q)
		}
	}
	for _, p := range lista {
		for _, c := range p.comuns {
			fmt.Printf("seção %s: comentário comum, não conferido: %s\n", p.secao, c)
		}
	}
	fmt.Printf("%d programas, %d resultados conferidos, %d linhas que não compilam, %d problemas\n", len(lista), certos, recusadas, ruins)
	if ruins > 0 {
		os.RemoveAll(pasta)
		os.Exit(1)
	}
}
