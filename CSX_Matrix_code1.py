"""
Computer Science X - Assignment 3: Matrices


Your job: fill in every method marked TODO.

Notes:
  * Row numbers are 1-based, matching the assignment wording
    (e.g. trixie.switchRows(3, 5) exchanges rows three and five).
  * Every operation should return a NEW Matrix and leave the original
    matrix unchanged. Use copy() to help with this.
  * Test your work by running:  python matrix_test.py
"""


class Matrix:

    # ------------------------------------------------------------------
    # Constructor
    # ------------------------------------------------------------------
    def __init__(self, rows, cols=None):
        """
        Two ways to build a Matrix:

            Matrix([[1, 2], [3, 4]])   # from a list of rows
            Matrix(3, 4)               # a 3 x 4 matrix of zeros
        """
        if cols is None:
            self.data = rows
            self.rows = len(rows)
            self.cols = len(rows[0])
        else:
            self.rows = rows
            self.cols = cols
            self.data = [[0] * cols for _ in range(rows)]

    # ------------------------------------------------------------------
    # Provided helpers (already done for you)
    # ------------------------------------------------------------------
    def copy(self):
        """Returns a new Matrix with the same entries as this one."""
        return Matrix([row[:] for row in self.data])

    @staticmethod
    def identity(n):
        """Returns the n x n identity matrix."""
        result = Matrix(n, n)
        for i in range(n):
            result.data[i][i] = 1
        return result

    def __eq__(self, other):
        """Lets you compare matrices with ==. Allows tiny round-off differences."""
        if self.rows != other.rows or self.cols != other.cols:
            return False
        return all(
            abs(self.data[i][j] - other.data[i][j]) < 1e-9
            for i in range(self.rows)
            for j in range(self.cols)
        )

    # ------------------------------------------------------------------
    # 1) print
    # ------------------------------------------------------------------
    def print(self):
        """Prints the matrix to the screen, one row per line."""
        for i in range(self.rows):
            print(self.data[i])
        # TODO
        #print("hi")

    # ------------------------------------------------------------------
    # 2) plus
    # ------------------------------------------------------------------
    
    def plus(self, m2): #i did this before i knew about temp
        """Returns the sum of this matrix and m2."""
        if (self.rows != m2.rows) or (self.cols != m2.cols):
            print("matrixes cannot add: returning self")
            return self
        else:
            plusmat = []
            for i in range(self.rows):
                plusrows = []
                for n in range(self.cols):
                    plusrows.append(self.data[i][n]+m2.data[i][n])
                plusmat.append(plusrows)
            plusmat = Matrix(plusmat)
            return plusmat
        # TODO
        pass

    # ------------------------------------------------------------------
    # 3) times
    # ------------------------------------------------------------------
    def times(self, m2): #i did this before i know abt temp
        matimes = []
        """Returns the product of this matrix times alice."""
        if self.cols != m2.rows:
            print("matrixes cannot multiply: returning self")
            return self
        else:
            multirows = []
            for i in range(self.rows):
                multirows=[]
                add = 0
                for n in range(m2.cols):
                    multi = 0
                    for e in range(m2.rows):
                        add = self.data[i][e]*m2.data[e][n]
                        multi = add +multi
                    multirows.append(multi)
                matimes.append(multirows)
        return (Matrix(matimes))


        # TODO
        pass

    # ------------------------------------------------------------------
    # 4) scalarTimesRow
    # ------------------------------------------------------------------
    def scalarTimesRow(self, scalar, rownumber): #i did this befoe i knew about temp
        """Returns a matrix with row `rownumber` multiplied by `scalar`."""
        if rownumber > (self.rows):
            print("the row does not exist: returning self")
            return self
        else:
            sacmat = []
            for i in range(self.rows):
                check = []
                for n in range(self.cols):
                    add = 0
                    if (i) == (rownumber-1):
                        add = self.data[i][n]*scalar
                        check.append(add)
                    else:
                        add = self.data[i][n]
                        check.append(add)
                sacmat.append(check)
            return (Matrix(sacmat))
        # TODO
        pass

    # ------------------------------------------------------------------
    # 5) switchRows
    # ------------------------------------------------------------------
    def switchRows(self, firstrow, secondrow): #i did this before i knew about temp
        """Returns a matrix with rows `firstrow` and `secondrow` exchanged."""
        if (firstrow > self.rows) or (secondrow > self.rows):
            print("the rows are not in the matrix: returning self")
            return self
        elif firstrow == secondrow:
            return Matrix(self)
        else:
            switmat = []
            for i in range(self.rows):
                entrow = []
                for n in range(self.cols):
                    add = 0
                    if i == (firstrow-1):
                        add = self.data[secondrow-1][n]
                    elif i == (secondrow-1):
                        add = self.data[firstrow-1][n]
                    else:
                        add = self.data[i][n]
                    entrow.append(add)
                switmat.append(entrow)
            return Matrix(switmat)
        # TODO
        pass

    # ------------------------------------------------------------------
    # 6) linearCombRows
    # ------------------------------------------------------------------
    def linearCombRows(self, scalar, firstrow, secondrow):
        """Returns a matrix where scalar times row `firstrow` is added to row `secondrow`."""
        scalmat = self.scalarTimesRow(scalar, firstrow)
        linmat = []
        for i in range(self.rows):
            rows = []
            for n in range(self.cols):
                add =0
                if i == (secondrow-1):
                    add = self.data[i][n]+scalmat.data[firstrow-1][n]
                else:
                    add = self.data[i][n]
                rows.append(add)
            linmat.append(rows)
        return Matrix(linmat)
        # TODO
        pass

    # ------------------------------------------------------------------
    # 7) rowreduce
    # ------------------------------------------------------------------
    def rowreduce(self):
        """
        Returns the reduced row echelon form of the matrix and prints it.
        Must work for matrices of any size.
        Hint: build it from switchRows, scalarTimesRow, and linearCombRows.
        """
        rdmat = self.copy()
        col = 0
        for i in range(rdmat.rows):
            #if (i+1) == rdmat.rows:
                #if rdmat.data[i][col] != 1:
                    #m = 1/rdmat.data[i][col]
                    #rdmat = rdmat.scalarTimesRow(m, i+1)
                #return rdmat
            if (rdmat.data[i][col]==0):# and ((i+2)<= rdmat.rows):
                for l in range(i+1,rdmat.rows):
                    if rdmat.data[l][col]!=0:
                        rdmat = rdmat.switchRows(i+1,l+1)
                        break
            if rdmat.data[i][col]!=1 and rdmat.data[i][col]!=0:
                p = 1/rdmat.data[i][col]
                rdmat = rdmat.scalarTimesRow(p, (i+1))      #I got rid of the repitition by changing the i row to one before doing anything to the other rows
            for n in range(rdmat.rows):
                if n!=i:
                    if rdmat.data[n][col]!=0:
                        if rdmat.data[n][col]==-1:
                            rdmat = rdmat.linearCombRows(1, (i+1), (n+1))
                        else:
                             if rdmat.data[i][col]!=0:
                                w = (-1*rdmat.data[n][col])/(rdmat.data[i][col])
                                rdmat = rdmat.linearCombRows(w,(i+1),(n+1))

                    '''if rdmat.data[i][col] == 1:
                        if rdmat.data[n][col]!=0:
                            if rdmat.data[n][col] == -1:                                  
                                rdmat = rdmat.linearCombRows(1, (i+1), (n+1))
                            elif rdmat.data[n][col]!= 0:
                                w = (-1*rdmat.data[n][col])/(rdmat.data[i][col])
                                rdmat = rdmat.linearCombRows(w,(i+1),(n+1))
                    else:
                        if rdmat.data[n][col]!=0:
                            p = 1/rdmat.data[i][col]
                            rdmat = rdmat.scalarTimesRow(p, (i+1))
                            if rdmat.data[n][col] == -1:
                                rdmat = rdmat.linearCombRows(1, (i+1), (n+1))
                            elif rdmat.data[n][col] != 0:
                                w = (-1*rdmat.data[n][col])/(rdmat.data[i][col])
                                rdmat = rdmat.linearCombRows(w,(i+1),(n+1))'''
            col = col+1
        for a in range(rdmat.rows):         #I dont want the -0.0 
            for b in range(rdmat.cols):
                rdmat.data[a][b]+=0.0
        return rdmat
        # TODO
        pass

    # ------------------------------------------------------------------
    # 8) invert
    # ------------------------------------------------------------------
    def invert(self):
        """
        Returns the inverse of a square, invertible matrix and prints it.
        Hint: row reduce the matrix placed side by side with the identity matrix.
        """
        #asuming that the input is a square, invertable matrix
        if self.rows != self.cols:
            print("Wong input not square; returning self")
            return self
        m1 = self.copy()
        con1 = self.cols
        m2 = self.copy()
        for i in range(m2.rows):
            for n in range(m2.cols):
                if i == n:
                    m2.data[i][n]= 1
                elif i!=n:
                    m2.data[i][n]=0
        for b in range(m1.rows):
            for q in range(m2.rows):
                if self.rowreduce().data[b][q] != m2.data[b][q]:
                    print("wrong input RREF is not identity, returning self")
                    return self
        for r in range(m1.rows):
            for c in range(m2.cols):
                m1.data[r].append(m2.data[r][c])
        m1.cols+=m2.cols
        #return m1
        m0 = m1.rowreduce()
        #return m0
        for w in range(m0.rows):
            for g in range(con1):
            #con1 = con1-1
                del (m0.data[w])[0]
        m0.cols =con1
        return m0

        # TODO
        pass


# ----------------------------------------------------------------------
# Try out your methods here
# ----------------------------------------------------------------------
if __name__ == "__main__":
    m1 = Matrix([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]])
    m2 = Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
    m3 = Matrix([[3,5,1,2],[4,2,8,5],[3,6,1,9]])
    m4 = Matrix([[1,1],[2,2]])
    m1.print()
    print("")

    #m2.print()
    print("")

    #(m1.plus(m2)).print()
    print("")

    #(m1.times(m2)).print()
    print("")
    (m1.scalarTimesRow(2,3)).print()
    print("")
    #(m1.switchRows(2,3)).print()
    print("")
    #(m1.linearCombRows(2,1,2)).print()
    print("")
    (m1.rowreduce()).print()
    print("")
    #(m3.rowreduce()).print()
    (m1.invert()).print()
    #print("")
    #(m3.invert()).print()
    print("")
    (m4.invert()).print()