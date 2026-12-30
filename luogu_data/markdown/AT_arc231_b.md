# AT_arc231_b [ARC231B] Three Mex

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 构造, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc231_b

## 题目描述

给定非负整数 $A, B, C$。判断是否存在满足以下三个条件的非负整数集合 $X, Y$；若存在，请给出一个例子。

- $X, Y$ 中的每个元素都是不超过 $2026$ 的非负整数。
- $\mathrm{mex}(X) = A$，$\mathrm{mex}(Y) = B$。
- 定义非负整数集合 $Z = \{\,x \oplus y \mid x \in X,\ y \in Y\,\}$，则 $\mathrm{mex}(Z) = C$。其中 $\oplus$ 表示按位异或运算。

每个输入文件包含 $T$ 组测试数据。

> **名词说明**：$\mathrm{mex}(S)$ 表示最小的不属于集合 $S$ 的非负整数。

## 输入格式

输入从标准输入按以下格式给出。其中 $case_i$（$1 \le i \le T$）表示第 $i$ 组测试数据。

```
T
case_1
case_2
⋮
case_T
```

每组测试数据格式如下：

```
A B C
```

## 输出格式

按 $case_1, case_2, \cdots, case_T$ 的顺序输出答案。对每组测试数据，输出如下：

- 若不存在满足条件的非负整数集合 $X, Y$，输出 `No` 并换行。
- 若存在满足条件的非负整数集合 $X, Y$，按以下格式输出一个例子。设 $N, M$ 分别为 $X, Y$ 的元素个数，$X_i$ 为 $X$ 的第 $i$ 个元素（$1 \le i \le N$），$Y_j$ 为 $Y$ 的第 $j$ 个元素（$1 \le j \le M$）。此处 $X_1, X_2, \cdots, X_N$ 必须两两不同，$Y_1, Y_2, \cdots, Y_M$ 也必须两两不同。若存在多组满足条件的集合 $X, Y$，任意一组都会被判为正确。

```
Yes
N X_1 X_2 ... X_N
M Y_1 Y_2 ... Y_M
```

## 样例

### 样例输入 #1

```text
4
2 3 6
1 1 0
0 0 1
0 0 0
```

### 样例输出 #1

```text
Yes
3 0 1 3
4 0 1 2 4
No
Yes
1 1
1 1
Yes
0
3 2026 10 4
```

## 提示

## 样例解释

- 第一组：取 $X = \{0, 1, 3\}$，$Y = \{0, 1, 2, 4\}$，则 $Z = \{0, 1, 2, 3, 4, 5, 7\}$，满足 $\mathrm{mex}(X) = 2$，$\mathrm{mex}(Y) = 3$，$\mathrm{mex}(Z) = 6$。
- 第二组：不存在满足条件的非负整数集合 $X, Y$。
- 第四组：$X, Y$ 可以为空集。

## 数据范围

- $1 \le T \le 10$
- $0 \le A \le 1000$
- $0 \le B \le 1000$
- $0 \le C \le 1000$
- 所有输入值均为整数。

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_arc231_b [ARC231B] Three Mex

- 作者：jiangyunuo（UID 1061050）
- 发布时间：2026-10-07 12:51
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/pgjtp7ud

### 大体思路：
本题是构造题。

我们从 $\mathrm{mex}$ 的定义出发，我们知道，其表示一个集合里最小未出现的自然数，所以，当题目告诉我们 $X$ 与 $Y$ 的 $\mathrm{mex}$ 时，我们已经可以确定一部分数了，我们可知 $X$ 中一定包含 $0 \sim A - 1$ 的数，$Y$ 中一定包含 $0 \sim B - 1$。

既然我们已经确定了这些元素了，我们就可以再确定第三个集合的部分元素了（我们假定这个集合为 $Z$），我们通过暴力枚举，来确定部分元素，注意本题数据范围，非常小，暴力枚举是可行的。如果其中枚举出来了一个 $C$，那么算是无解了。

对于 $Z$ 中剩下的，我们还得构造一下。$X$ 和 $Y$ 中的元素是不可以超过 $2026$ 的，而 $A、B、C \le 1000$。作为 OIer，我们敏锐地注意到，中间差了 $1026$，但这个数字不是重点，重点是 $1024$ 这个数字，$1024$ 刚好比 $1026$ 小，同时还是 $2$ 的次幂。

我们将 $1024$ 转化为二进制，我们会发现，其只包括一个 $1$，而且，其他 $1000$ 以内的数是绝对不包含这个 $1$ 的，所以我们想到，可以在 $Y$ 中加入 $1024$，$X$ 加入 $1024+i$。对于 $X$ 中原有的比 $A$ 小的数，异或上 $1024$ 只会更大，最后肯定比 $C$ 大，而新加入的数会比 $A$ 大，与 $Y$ 中原有的异或出来也还是会大于或等于 $1024$，不会与 $C$ 相等，而新加入的与 $1024$ 异或可以得到 $i$，我们可以达到我们想要的效果。

### 代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
int t,a,b,c,k;
bool z[5005];
set<int>x;
set<int>y;
int main(){
	cin>>t;
	while(t--){
		memset(z,0,sizeof(z)); 
		cin>>a>>b>>c;
		for(int i=0;i<a;i++){
			for(int j=0;j<b;j++){
				k=i^j;
				z[k]=1;
			}
		}
		if(z[c]){
			cout<<"No"<<endl;
			continue;
		}
		x.clear();
		y.clear();
		for(int i=0;i<a;i++){
			x.insert(i);
		}
		for(int i=0;i<b;i++){
			y.insert(i);
		}
		for(int i=0;i<c;i++){
			if(!z[i]){
				x.insert(1024);
				y.insert(1024+i);
			}
		}
		cout<<"Yes"<<endl;
		cout<<x.size()<<" "; 
		for(auto it=x.begin();it!=x.end();it++){
			cout<<*it<<" ";
		}
		cout<<endl;
		cout<<y.size()<<" ";
		for(auto it=y.begin();it!=y.end();it++){
			cout<<*it<<" ";
		}
		cout<<endl;
	}
	return 0;
}
```

---

### 题解 2：题解：[ARC231B] Three Mex

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-10-04 22:42
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/7qn78xuv

当存在整数 $x\in [0,A-1]$ 与 $y\in[0,B-1]$ 使 $x \oplus y=C$，则答案为 $0$。

否则构造 $X = \{0,1,\cdots,A-1,2^{10}\}$，$Y = \{0,1,\cdots,B-1,2^{10},2^{10}+1,\cdots,2^{10}+C-1\}$。

由于 $\text{mex}(X)=A$，所以 $X$ 必有 $0,1,\cdots,A-1$ 必没有 $A$，同理 $Y$ 也是。所以判无解的部分正确。

而构造中，对于 $1\le i< 2^{10}$ 满足 $2^{10}\oplus 2^{10}+i=i$，所以一定可以取到 $[0,C-1]$。注意到这也取不到 $C$，所以构造也是正确的。

---

### 题解 3：题解：AT_arc231_b [ARC231B] Three Mex

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-10-08 07:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jep2f3b9

我们可以发现，$\forall i \in [0,A),i \in X$，且 $A \not \in X$。$Y$ 同理。因此先将 $[0,A)$ 中的元素放进 $X$ 中，将 $[0,B)$ 中的元素放进 $Y$ 中。

此时已经会产生一些 $x \in X,y \in Y$ 满足 $x \oplus y \in [0,Z]$ 了，提前判掉。

对于 $[0,Z)$ 中剩下缺失的部分，我们设 $z$ 为某个缺失的数，构造 $x = z + 1024,y=1024$，就可以凑出 $z$ 了。

:::success[CODE]
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 2e+3 + 3;
int T, A, B, C;
int a[maxn], b[maxn], c[maxn];
inline void GOGOGO() {
    cin >> A >> B >> C;
    int n = 0, m = 0;
    for (int i = 0; i < A; i++) a[++n] = i;
    for (int i = 0; i < B; i++) b[++m] = i;
    for (int i = 0; i < C; i++) c[i] = 0;
    for (int i = 0; i < A; i++) {
        for (int j = 0; j < B; j++) {
            int x = i ^ j;
            if (x == C) {
                cout << "No" << '\n';
                return;
            } else if (x < C) c[x] = 1;
        }
    }
    for (int i = 0; i < C; i++) {
        if (!c[i]) {
            a[++n] = i + 1024;
            if (b[m] != 1024) b[++m] = 1024;
        } 
    }
    cout << "Yes" << '\n';
    cout << n << ' ';
    for (int i = 1; i <= n; i++) cout << a[i] << ' ';
    cout << '\n';
    cout << m << ' ';
    for (int i = 1; i <= m; i++) cout << b[i] << ' ';
    cout << '\n';
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> T;
    while (T--) GOGOGO();
    return 0;
}
```

:::

---

### 题解 4：题解：AT_arc231_b [ARC231B] Three Mex

- 作者：New_Void（UID 1048576）
- 发布时间：2026-10-07 12:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mj300aux

## [AT_arc231_b [ARC231B] Three Mex](https://www.luogu.com.cn/problem/AT_arc231_b)

### 思路

考虑一下限制 $A$ 和 $B$ 和 $C$ 均小于等于 $1000$，但你能填的数的大小最大却能到 $2026$。

首先第一步，要使得 $\mathrm{mex}(X) = A$，$\mathrm{mex}(Y) = B$ 那么集合 $X$ 定然包含 $0$ 到 $A-1$ 的所有数且不能包含 $A$，集合 $Y$ 定然包含 $0$ 到 $B-1$ 的所有数且不能包含 $B$，那么我们可以先把 $X$ 和 $Y$ 放上以上数字，然后算出集合 $Z$ 此时有了什么。

那么为了使得集合 $\mathrm{mex}(Z) = C$，所以集合 $Z$ 定然包含 $0$ 到 $C-1$ 的所有数且不能包含 $C$，所以当我们此时通过 $X$，$Y$ 只填充 $0$ 到 $A-1$ 和 $0$ 到 $B-1$ 算出来集合 $Z$ 包含 $C$，那么定然无解。

那我们考虑遍历 $0$ 到 $C-1$ 的每一个数，看集合 $Z$ 是否包含，如果不包含，我们就要进行构造了，构造需要使得如果加入这个数字 $P$，需要使得 $P$ 不能跟任何 $X$ 或 $Y$ 集合内的数字异或成 $C$，那什么数字在这种情况下不能异或成 $C$ 呢，我们可以想到如果用 $1024$ 作为一个数字，那么它异或任何一个数字都定然会超过 $C$ 的大小，且因为 $A$ 和 $B$ 和 $C$ 都小于等于 $1000$，所以我们要在集合 $Z$ 中填入的数定然也小于 $C$，所以这个数字异或加上 $1024$ 定然不超过 $2024$，完全符合值域限制，所以我们可以在集合 $X$ 放入 $1024+x$，在集合 $Y$ 放入 $1024$，这样一异或就是 $x$，$x$ 为集合 $Z$ 中缺少需要我们放的那个数。

### Code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define pb(x) insert(x)
#define mp(x,y) make_pair(x,y)
#define lowbit(x) (x&(-x))
#define ls (u<<1)
#define rs (u<<1|1)
#define pii pair<int,int>
#define all(v) v.begin(),v.end()
int read(){
    int k=0,f=1;
    char c=getchar();
    while(c<'0' || c>'9'){
        if(c=='-') f=-1;
        c=getchar();
    }
    while(c>='0'&&c<='9') k=k*10+c-'0',c=getchar();
    return k*f;
}
void write(int x){
    if(x<0) putchar('-'),x=-x;
    if(x<10) putchar(x+'0');
    else write(x/10),putchar(x%10+'0');
}
const int N=1e6+10;
int vec[N];
void solve(){
    int a=read(),b=read(),c=read();
    set<int> s;
    for (int i=0;i<=a-1;i++){
        for (int j=0;j<=b-1;j++) s.insert(i^j);
    }
    set<int> x,y;
    for (int i=0;i<=a-1;i++) x.pb(i);
    for (int i=0;i<=b-1;i++) y.pb(i);
    if (s.count(c)){
        cout<<"No"<<'\n';
        return ;
    }
    cout<<"Yes"<<'\n';
    for (int i=0;i<=c-1;i++){
        if (!s.count(i)){
            x.pb(1024);
            y.pb(1024+i);
        }
    }
    y.pb(2026);
    cout<<x.size()<<" ";
    for (int i:x) cout<<i<<" ";
    cout<<'\n';
    cout<<y.size()<<" ";
    for (int i:y) cout<<i<<" ";
    cout<<'\n';
}
signed main(){
    int T=read();
    while (T--) solve();
    return 0;
}
```

---

### 题解 5：题解：AT_arc231_b [ARC231B] Three Mex

- 作者：signed_long_long（UID 741314）
- 发布时间：2026-10-07 09:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pigt5104

首先显然集合 $X$ 需包含 $0\sim a-1$ 的所有数字，集合 $Y$ 同理。注意到 $a,b\le 1000$，所以我们可以标记出所有此时集合 $Z$ 的数字。接着枚举所有 $0\sim c-1$ 间仍未在集合 $Z$ 中的数字。

设一个数为 $i$，那么我们要找两个数 $j,k$，分别塞进集合 $X$ 和 $Y$ 里，同时要判断 $j\oplus c$ 是否在集合 $Y$ 里。（异或逆运算判断 $j$ 的加入是否会使得集合 $Z$ 中存在 $c$）$k$ 也同理。

这样做集合 $Z$ 显然包含了 $0\sim c-1$ 的所有整数，而因为判断的存在，也不会包含 $c$。

贴个[代码](https://atcoder.jp/contests/arc231/submissions/79772514)。

---

### 题解 6：题解：AT_arc231_b [ARC231B] Three Mex

- 作者：stripe_python（UID 928879）
- 发布时间：2026-10-08 14:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/26c6rofr

感觉就是，胡乱构造一下就对完了。

显然 $0 \sim a-1$ 和 $0 \sim b-1$ 都要扔到集合里。我们希望凑出 $0 \sim c-1$ 且凑不出 $c$，枚举 $i=0,1,\cdots c-1$ 和 $x=0,1,\cdots,2026$，判断将 $x$ 扔进集合里能不能凑出 $i$，合法就保留下来，找不到就无解。

合法条件是 $x$ 原本不在，且扔进 $x$ 后凑不出 $c$。

复杂度 $O(T \times nV)$，其中 $n \le 10^3$，$V=2026$ 可以通过。

赛时实现有点爆，还需要特判 $a=b=c=0$ 的情形。

```cpp line-numbers
#define int long long
const int N = 1e5 + 5;
int a, b, c, A[N], B[N], C[N];

void _main() {
    cin >> a >> b >> c;
    if (a == 0 && b == 0 && c == 0) {
        cout << "Yes\n0\n3 2026 10 4\n"; return;
    }
    fill(A, A+N, 0), fill(B, B+N, 0), fill(C, C+N, 0);
    for (int i = 0; i < a; i++) A[i] = 1;
    for (int i = 0; i < b; i++) B[i] = 1;
    for (int i = 0; i < a; i++)
        for (int j = 0; j < b; j++) C[i^j]=1;
    if (C[c]) return cout << "No\n", void();
    for (int i = 0; i < c; i++) {
        if (C[i]) continue;
        bool fl = false;
        for (int j = 0; j <= 2026; j++) {
            if ((i^j) > 2026) continue;
            if (!A[j] && !B[i^j] && !B[c^j] && !A[i^j^c]
                && j != a && (i^j) != b) {
                A[j] = 1, B[i^j] = 1;
                for (int k = 0; k <= 2026; k++)
                    if (B[k]) C[k^j] = 1;
                for (int k = 0; k <= 2026; k++)
                    if (A[k]) C[i^j^k] = 1;
                fl = 1; break;
            } 
            if (!B[j] && !A[i^j] && !A[c^j] && !B[i^j^c]
                && j != b && (i^j) != a) {
                B[j] = 1, A[i^j] = 1;
                for (int k = 0; k <= 2026; k++)
                    if (A[k]) C[k^j] = 1;
                for (int k = 0; k <= 2026; k++)
                    if (B[k]) C[i^j^k] = 1;
                fl = 1; break;
            } 
        }
        if (!fl) return cout << "No\n", void();
    }
    assert(count(C, C+c, 1) == c);
    assert(!C[c]);
    cout << "Yes\n";
    cout << count(A, A+2027, 1) << ' ';
    for (int i = 0; i <= 2026; i++) if (A[i]) cout << i << ' ';
    cout << '\n';
    cout << count(B, B+2027, 1) << ' ';
    for (int i = 0; i <= 2026; i++) if (B[i]) cout << i << ' ';
    cout << '\n';
}
```

---

### 题解 7：ARC231B

- 作者：wizard_Marshall（UID 474470）
- 发布时间：2026-10-04 22:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pk0cfmri

如果不存在 $x\oplus y = C(0\le x <A,0\le y < B)$，则构造 $X=\{0,1,\dots A-1, 2^{10}\}$，$Y=\{ 0,1,\dots B-1,2^{10}, 2^{10}+1,\dots  2^{10}+C-1\}$ 即可。


由于 $A,B,C\le 1000 <1024$，考虑存在 $2^{10}$ 称之为高位。低位异或高位结果只能大于 $C$，高位异或高位只可能得到 $0,1\dots C-1$，因此条件满足。

```cpp
#include <bits/stdc++.h>
using namespace std;

signed main() {
    int T;
    cin >> T;
    while (T--) {
        int A, B, C;
        scanf("%d%d%d", &A, &B, &C);
        bool f = 1;
        for (int i = 0; i < A; i++) {
            for (int j = 0; j < B; j++) {
                if ((i ^ j) == C) {
                    f = 0;
                    break;
                }
            }
            if (!f)break;
        }
        if (!f) {
            printf("No\n");
            continue;
        }
        vector <int> a, b;

        for (int i = 0; i < A; i++)a.push_back(i);
        a.push_back(1024);

        for (int i = 0; i < B; i++)b.push_back(i);
        for (int i = 0; i < C; i++)b.push_back(1024 + i);

        printf("Yes\n%d\n", (int)a.size());
        for (auto i : a)printf("%d ", i);printf("\n");
        printf("%d\n", (int)b.size());
        for (auto i : b)printf("%d ", i);printf("\n");
    }
    return 0;
}
```

---

### 题解 8：题解：AT_arc231_b [ARC231B] Three Mex

- 作者：Lekker（UID 1065543）
- 发布时间：2026-10-05 20:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/k05hzacv

## 题意

给定非负整数 $A,B,C$，构造两个非负整数集合 $X,Y$，满足：

- $\operatorname{mex}(X)=A$

- $\operatorname{mex}(Y)=B$

- 令 $Z=\{x\oplus y\mid x\in X, y\in Y\}$，则 $\operatorname{mex}(Z)=C$。

如果无解，输出 `No`；否则输出 `Yes` 和构造方案。

## 题解

首先对于 $\operatorname{mex}(X)=A,\ \operatorname{mex}(Y)=B$ 的限制，显然 $X$ 中一定包含 $0,1,2,\dots,A-1$，$Y$ 中一定包含 $0,1,2,\dots,B-1$。这样一来 $Z$ 中就一定会包含 $x\oplus y\mid x\in[0,A-1],y\in[0,B-1]$ 中的数，可以 $O(AB)$ 枚举出每个数是否出现在 $Z$ 中。

如果 $C$ 已经出现在 $Z$ 中了，那么一定无解。接下来考虑向 $X$ 和 $Y$ 中添加数，使 $0,1,2,\dots,C-1$ 都出现在 $Z$ 中。

一开始可能会想到向 $X$ 或 $Y$ 中加入一个数，并让这个数分别与之前的数异或，但是这样可能异或出 $C$，而且组合太多，很难控制。

其实我们就是想要让新加入的数和之前的 $[0,A-1],\ [0,B-1]$ 异或后尽量不产生影响。注意到可以加入的数最大是 $2026$，而 $A,B,C\le 1000$，从二进制的角度考虑，$A,B,C$ 的二进制第 $10$ 位是 $0$。于是我们可以向 $X$ 中插入 $2^{10}$，向 $Y$ 中插入 $2^{10}+k$，其中 $k$ 为 $[0,C-1]$ 中没有出现在 $Z$ 中的数。这样一来，异或值为 $k$。而且由于新插入的数 $\ge 2^{10}$，而原来的数 $\le 1000 < 2^{10}$，所以新数和原数异或后，值一定 $\ge 2^{10} > C$，也就一定对 $Z$ 的答案没有影响。

时间复杂度 $O(AB+C)$。

## 赛时代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2026+10;
int t,a,b,c,x[N],n,y[N],m;
bool hv[N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>t;
	while(t--){
		cin>>a>>b>>c;
		for(int i=0;i<N;i++) hv[i]=0;
		n=m=0;
		for(int i=0;i<a;i++){
			x[++n]=i;
		}
		for(int j=0;j<b;j++){
			y[++m]=j;
		}
		for(int i=1;i<=n;i++){
			for(int j=1;j<=m;j++){
				hv[x[i]^y[j]]=1;
			}
		}
		if(hv[c]){
			cout<<"No\n";
			continue;
		}
		x[++n]=(1<<10);
		for(int i=0;i<c;i++){
			if(!hv[i]){
				y[++m]=(1<<10)+i;
			}
		}
		cout<<"Yes\n";
		cout<<n;
		for(int i=1;i<=n;i++) cout<<" "<<x[i];
		cout<<endl;
		cout<<m;
		for(int i=1;i<=m;i++) cout<<" "<<y[i];
		cout<<endl;
	}
	return 0;
}
```

---

### 题解 9：题解：AT_arc231_b [ARC231B] Three Mex

- 作者：zhujianheng（UID 941743）
- 发布时间：2026-10-07 13:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gg3j7ah5

简单题。显然如果存在 $0 \le i<a,0 \le j<b,i \oplus j=c$ 则无解。考虑到 $x \oplus (x \oplus y)=y$，于是可以尝试这样构造，让 $x$ 中存在一个大数 $M=1024$，$y$ 中存在 $M \oplus (0,\cdots,c-1)$，则 $y$ 中这些数必然大于等于 $1024$，也即超过 $b$。这时再在 $x,y$ 中放入 $0,\cdots,a-1,0,\cdots,b-1$ 即可，此时显然有 $\operatorname{mex}(A)=a,\operatorname{mex}(B)=b,\operatorname{mex}(C)=c$，且有 $\max_{i \in A} i=1024<2026,\max_{i \in B} i=2023<2026$，其中 $C$ 为对于任意 $a \in A,b \in B$，$a \oplus b$ 构成的集合。构造时间复杂度 $O(n)$。

---

### 题解 10：（*500, 构造）AT_arc231_b [ARC231B] Three Mex 题解

- 作者：joe_zxq（UID 623577）
- 发布时间：2026-10-07 09:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8el93atm

显然无解的情况为，存在 $0 \le i < A, 0 \le j < B$，使得 $i \oplus j=C$。

下面定义区间整数集合 $I(l,r)$ 表示所有满足 $l \le x \le r$ 的整数 $x$ 构成的集合。

注意到 $A,B,C \le 10^3$，但是 $X,Y$ 中数最高可达 $2026$，于是构造 $X=I(0,A-1) \cup I(2^{10},C-1+2^{10})$ 与 $Y=I(0,B-1) \cup \{2^{10}\}$。这样构造的优点就是利用了 $i + 2^{10}$ 中的元素与 $2^{10}$ 的异或值等于 $i$，并且 $1000 < i+2^{10} \le 2026$，在范围限制内且不会对 $1000$ 以下的部分造成影响。

::::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;

#define ll long long

ll tc, a, b, c;
set<ll> x, y, z;

void output(set<ll>& s) {
	cout << (ll)s.size() << " ";
	for (ll o : s) {
		cout << o << " ";
	}
	cout << "\n";
}

void init() {
	x.clear();
	y.clear();
	z.clear();
}

void solve() {
	init();
    cin >> a >> b >> c;
    for (ll i = 0; i < a; i++) {
    	x.insert(i);
	}
	for (ll i = 0; i < b; i++) {
    	y.insert(i);
	}
    for (ll i = 0; i < a; i++) {
    	for (ll j = 0; j < b; j++) {
    		z.insert(i ^ j);
		}
	}
	if (z.find(c) != z.end()) {
		cout << "No\n";
		return;
	}
	for (ll i = 0; i < c; i++) {
		x.insert(i + 1024);
	}
	y.insert(1024);
	cout << "Yes\n";
	output(x);
	output(y);
}

int main() {
	cin >> tc;
	while (tc--) {
		solve();
	}
    return 0;
}
```
::::

---

### 题解 11：题解：AT_arc231_b [ARC231B] Three Mex

- 作者：Iruka_Okazaki（UID 507374）
- 发布时间：2026-10-07 10:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/98oghqwv

首先我们需要把 $0\sim A-1,0\sim B-1$ 加到集合中然后再判断是否会出现 $C$，如果都不会的话，那么我们可以考虑直接在 $X$ 加入 $1024$，然后在 $B$ 中加入 $1024,1025,\sim 1024 + C - 1$。我们注意到 $1024+C-1 < 2026$ 且对于 $0\sim A-1,0\sim B-1$ 异或后面的时候肯定会出现一个 $\ge 1024$ 的数，肯定不会出 $C$。所以我们怎么构造就是对的。


```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

bool ban[3010],have[3010],check[3010];
void solve()
{
    int A,B,C;cin >> A >> B >> C;
    for(int i = 0;i <= 3000;i++)ban[i] = have[i] = check[i] = 0;
    for(int i = 0;i < A;i++)for(int j = 0;j < B;j++)if((i ^ j) == C)return cout << "No\n",void();
    set<int> X,Y;for(int i = 0;i < A;i++)X.insert(i);for(int i = 0;i < B;i++)Y.insert(i);
    X.insert(1024);
    for(int i = 0;i < C;i++)Y.insert(1024 + i);
    for(int x : X)for(int y : Y)check[x ^ y] = 1;
    if(check[C])return cout << "No\n",void();
    cout << "Yes\n";
    cout << X.size() << " ";for(int x : X)cout << x << " ";cout << '\n';
    cout << Y.size() << " ";for(int y : Y)cout << y << " ";cout << '\n';
}

signed main(){int T;cin >> T;while(T--)solve();}
```

---

