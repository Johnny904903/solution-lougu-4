# AT_abc024_d [ABC024D] 動的計画法

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc024_d

## 题目描述

高桥君使用了一张很大的方格纸，纸上共划分横纵各 $10^8$ 个小格子，他要完成一个挑战：

「从最左下角开始，每次只能向右或向上移动一格，计算到达每个小格子的方法总数，并将结果对 $1,000,000,007$ 取余。」

高桥君喜欢动态规划方法，因此很快意识到可以通过下面的算法来解决：

1. 在最左边的一整列和最下边的一整行的所有格子中填上数字 $1$。
2. 对于其他未填数字的格子，如果该格子的左边和下边的格子都已经填了数字，则将这两个格子里的数字相加，并将结果对 $1,000,000,007$ 取余后填入当前格子。
3. 重复步骤 2，直到所有格子都填上数字。

通过这个方法，高桥君在方格纸上完成了「从左下角到达每个格子的路径数，对 $1,000,000,007$ 取余」的计算。

然而，在完成后，由于过于兴奋，他不小心撕掉了一部分方格纸。现在他手中只剩下包含某个格子及其上方和右方这些格子的方格纸碎片。他想将碎片放回原位，但因为方格纸太大，所以找不到正确的位置。

根据碎片上的信息，请帮高桥君找出这块碎片原来在方格纸中的具体位置。

给定的是某个初始位置 $(r, c)$ 以及其相邻的两个位置 $(r, c+1)$ 和 $(r+1, c)$ 中的整数 $A$、$B$ 和 $C$，请找出 $r$ 和 $c$ 的值。

注意，最左下角的格子位置是用 $(0, 0)$ 表示。

## 输入格式

输入为以下格式，通过标准输入给出：

> $ A $ $ B $ $ C $

- 第一行给出了 $(r, c)$ 位置的整数 $A$，满足 $0 \leq A < 1,000,000,007$。
- 第二行给出了 $(r, c+1)$ 位置的整数 $B$，满足 $0 \leq B < 1,000,000,007$。
- 第三行给出了 $(r+1, c)$ 位置的整数 $C$，满足 $0 \leq C < 1,000,000,007$。
- 给定的 $A$、$B$ 和 $C$ 一定能找到满足 $0 \leq r, c < 99,999,999$ 的解。

## 输出格式

输出两个整数 $r$ 和 $c$，用空格隔开，表示碎片原来所在的行和列。若有多个可能的解，请输出 $r$ 最小的组合；若仍有多种可能，则输出其中 $c$ 最小的。输出末尾应包含一个换行。

## 样例

### 样例输入 #1

```text
15
35
21
```

### 样例输出 #1

```text
4 2
```

### 样例输入 #2

```text
126
252
210
```

### 样例输出 #2

```text
5 4
```

### 样例输入 #3

```text
144949225
545897619
393065978
```

### 样例输出 #3

```text
314159 365358
```

## 提示

### 样例解释

高桥君手里的碎片如下：

![](https://img.atcoder.jp/img/abc/024/quweiroewqor/C_2.png)

该碎片可能源自下图所示位置：

![](https://img.atcoder.jp/img/abc/024/quweiroewqor/C_3.png)

 **本翻译由 AI 自动生成**

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_abc024_d [ABC024D] 動的計画法

- 作者：yhr__（UID 1584704）
- 发布时间：2026-12-26 11:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bgyf048a

## 思路

由题目意思可以推出这个~~小~~式子

$$
A=C_{r+c}^r\\
B=C_{r+c+1}^r\\
C=C_{r+c+1}^{r+1}\\
A=\frac{(r+c)!}{r!c!}\\
B=\frac{(r+c+1)!}{r!(c+1)!}\\
C=\frac{(r+c+1)!}{(r+1)!c!}\\
$$

三个组合数的阶乘只差一维，直接作比就能把公共部分约掉，露出关于 $r,c$ 的一次式：

$$
\frac{A}{B}=\frac{c+1}{r+c+1}\\
\frac{A}{C}=\frac{r+1}{r+c+1}\\
$$

相加时分子 $(c+1)+(r+1)=r+c+2$，恰好比分母多 $1$，所以和一定形如 $1+\frac{1}{r+c+1}$：

$$
\frac{A}{B}+\frac{A}{C}=\frac{r+c+2}{r+c+1}\\
\frac{r+c+2}{r+c+1}=\frac{AB+AC}{BC}\\
\frac{1}{r+c+1}=\frac{AB+AC}{BC}-1\\
\frac{1}{r+c+1}=\frac{AB+AC-BC}{BC}\\
$$

这里要**先通分、再取倒数**，容易错写成 $\frac{BC}{AB+AC}-1$：

$$
r+c+1=\frac{BC}{AB+AC-BC}\\
$$

后面反复出现的分母记作 $D=AB+AC-BC$。把它代回两个比值时，$\frac{A}{C}\cdot BC$ 约掉 $C$、$\frac{A}{B}\cdot BC$ 约掉 $B$，分子分别剩 $AB$ 和 $AC$：

$$
\text{由}\frac{A}{C}=\frac{r+1}{r+c+1}\text{可知：}\\
r+1=\frac{A}{C}(r+c+1)\\
r+1=\frac{A}{C}\frac{BC}{AB+AC-BC}\\
r=\frac{AB}{AB+AC-BC}-1\\
\text{同理，由}\frac{A}{B}=\frac{c+1}{r+c+1}\text{可知：}\\
c+1=\frac{A}{B}(r+c+1)\\
c+1=\frac{A}{B}\frac{BC}{AB+AC-BC}\\
c=\frac{AC}{AB+AC-BC}-1\\
$$

最后得到了 $r$ 和 $c$ 关于 $A$、$B$、$C$ 在模 $mod$（$1000000007$）下的解。$mod$ 是素数，由[费马小定理](https://oi-wiki.org/math/number-theory/fermat/) $x^{mod-1}\equiv1\pmod{mod}$ 得 $x^{-1}\equiv x^{mod-2}\pmod{mod}$，所以带模运算的除法用快速幂求逆元后相乘即可；$r+c+1<mod$ 时 $A,B,C,D$ 均不为 $0$，逆元一定存在。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define mod 1000000007
int ksm(int a,int b,int p){
    int res=1;
    while(b){
        if(b&1)res=(__int128)res*(__int128)a%(__int128)p;
        a=(__int128)a*(__int128)a%(__int128)p;
        b>>=1;
    }
    return res;
}
signed main(){
    int a,b,c;
    cin>>a>>b>>c;
    cout<<(((a*b)%mod*ksm(a*b+a*c-b*c,mod-2,mod)-1)%mod+mod)%mod<<' ';
    cout<<(((a*c)%mod*ksm(a*b+a*c-b*c,mod-2,mod)-1)%mod+mod)%mod;
    return 0;
}
```

>本文的标点、空格与 Markdown 排版由生成式 AI（GenAI）辅助润色，思路、论证与代码为作者原创。

---

### 题解 2：AT_abc024_d 動的計画法 题解

- 作者：aaa_Pigeon（UID 487383）
- 发布时间：2025-09-11 21:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/favcnc8e

## 题解

首先我们将从 $ (0, 0) $ 走到 $ (x, y) $ 的方案数转换为向右走 $ x $ 次，向上走 $ y $ 次的方案数，可以得出方案数为 $ \binom{x + y}{x} $。

由这个结论我们可以得到:

$$
A = \binom{r + c}{r} = \frac{(r + c)!}{r! c!}, B = \binom{r + c + 1}{r} = \frac{(r + c + 1)!}{r! (c + 1)!}, C = \binom{r + c + 1}{r + 1} = \frac{(r + c + 1)!}{(r + 1)! c!}
$$

$ A $ 和 $ B $，$ A $ 和 $ C $ 看起来很相似，所以我们可以考虑将它们分别相除一下:

$$
\frac{B}{A} = \frac{r + c + 1}{c + 1}, \frac{C}{A} = \frac{r + c + 1}{r + 1}
$$

Wow，居然得到了一个二元一次方程组，容易解得：

$$
r = \frac{A C - B C}{B C - A B - A C}, c = \frac{A B - B C}{B C - A C - A B}
$$

处理取模用乘法逆元即可。

## 代码

```cpp
#include <bits/stdc++.h>
#define Code using
#define by namespace
#define zzx std
Code by zzx;

const long long mod = 1000000007ll;

long long a, b, c;

long long q_pow(long long u, long long v) {
	long long res = 1ll;
	while(v) {
		if(v & 1ll) res = res * u % mod;
		u = u * u % mod; v >>= 1;
	}
	return res;
}

long long Inv(long long u) {
	return q_pow(u, mod - 2ll);
}

int main() {
	cin >> a >> b >> c;
	cout << (a * c % mod - c * b % mod + mod) % mod * Inv((c * b % mod - a * b % mod - a * c % mod + 2ll * mod) % mod) % mod << ' ';
	cout << (a * b % mod - b * c % mod + mod) % mod * Inv((b * c % mod - a * c % mod - a * b % mod + 2ll * mod) % mod) % mod << '\n';
	return 0;
}
```

---

