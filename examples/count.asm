// A variable and a forward reference to END.
@counter
M=1
D=M-1
@END
D;JGT
@counter
M=M+1
(END)
@END
0;JMP
