%{
#include <stdio.h>

int line = 1;
extern FILE *yyin;

static void count_newlines(const char *text) {
    const char *p = text;
    while (*p != '\0') {
        if (*p == '\n') {
            line++;
        }
        p++;
    }
}
%}

%%
"//"[^\n]*    { printf("%d\t%s\tcomment\n", line, yytext); }

"/*"([^*]|\*+[^*/])*\*+"/"    {
    printf("%d\t%s\tcomment\n", line, yytext);
    count_newlines(yytext);
}

"auto"|"break"|"case"|"char"|"const"|"continue"|"default"|"do"|"double"|"else"|"enum"|"extern"|"float"|"for"|"goto"|"if"|"int"|"long"|"register"|"return"|"short"|"signed"|"sizeof"|"static"|"struct"|"switch"|"typedef"|"union"|"unsigned"|"void"|"volatile"|"while" {
    printf("%d\t%s\tkeyword\n", line, yytext);
}

[0-9]+(\.[0-9]+)?    { printf("%d\t%s\tconstant\n", line, yytext); }

[a-zA-Z_][a-zA-Z0-9_]*    { printf("%d\t%s\tidentifier\n", line, yytext); }

"=="|"!="|"<="|">="|"<"|">"|"&&"|"||"    { printf("%d\t%s\tlogical_op\n", line, yytext); }

"="    { printf("%d\t%s\tassign_op\n", line, yytext); }

"++"|"--"|"+"|"-"|"*"|"/"    { printf("%d\t%s\tarithmetic_op\n", line, yytext); }

";"|":"|","    { printf("%d\t%s\tpunctuation\n", line, yytext); }

"("|")"|"["|"]"|"{"|"}"    { printf("%d\t%s\tparenthesis\n", line, yytext); }

\n    { line++; }

[ \t\r]+    { }

.    { printf("%d\t%s\tunknown\n", line, yytext); }

%%

int yywrap(void) {
    return 1;
}

int main(void) {
    FILE *fp = fopen("lab_3.c", "r");
    if (!fp) {
        printf("File not found\n");
        return 1;
    }

    yyin = fp;
    yylex();

    fclose(fp);
    return 0;
}