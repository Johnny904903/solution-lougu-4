# AT_arc208_c [ARC208C] Mod of XOR

- 难度：提高+/省选−（difficulty=5）
- 标签：位运算, 构造, Ad-hoc, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc208_c

## 题目描述

给定正整数 $C$ 和 $X$，且 $C, X < 2^{30}$。

请判断是否存在一个正整数 $n$，满足以下所有条件，如果存在，请给出一个这样的 $n$。

- $1 \leq n < 2^{60}$
- $(n \oplus C) \bmod n = X$

这里 $n \oplus C$ 表示 $n$ 和 $C$ 的按位异或操作。

有 $T$ 组测试数据，需要分别解决。

什么是按位异或？非负整数 $X$ 和 $Y$ 的按位异或 $X \oplus Y$ 定义如下：

- $X \oplus Y$ 用二进制表示时，当且仅当 $X$ 和 $Y$ 在对应的 $2^k$ 位（$k\geq 0$）有一位为 $1$ 时，该位为 $1$，否则为 $0$。

例如，$3 \oplus 5 = 6$（二进制：$011 \oplus 101 = 110$）。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$  

每组测试数据格式为：

> $C$ $X$

## 输出格式

对于每组测试数据，如果不存在满足条件的 $n$，输出 $-1$。

否则，输出满足条件的 $n$。

如果有多个满足条件的 $n$，输出其中任意一个均可。

多组测试结果按顺序换行输出。

## 样例

### 样例输入 #1

```text
3
10 6
2 3
777 153
```

### 样例输出 #1

```text
7
-1
208
```

## 提示

### 样例解释 1

考虑第一组测试数据。

$n=7$ 满足所有条件，因为 $(n\oplus C) \bmod n = (7 \oplus 10) \bmod 7 = 13 \bmod 7 = 6 = X$。因此，首行输出 $7$ 是可接受的。

除此之外，输出 $n=12, 18, 19$ 等等也都是可接受的。

### 数据范围

- $1\leq T\leq 2\times 10^5$
- $1\leq C, X < 2^{30}$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_arc208_c [ARC208C] Mod of XOR

- 作者：P2441M（UID 1063026）
- 发布时间：2025-10-12 23:06
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/2x5utk18

$\text{Upd 2025/10/24}$：修正了一处笔误，感谢 @[odt63](https://www.luogu.com.cn/user/385165) 指正。

## 题意

给定 $C,X$，构造一个 $n(1\leq n<2^{60})$ 使得 $(n\oplus C)\bmod{n}=X$，或报告无解。多测，$1\leq T\leq 2\times 10^5$，$1\leq C,X<2^{30}$。

## 题解

神人构造题。

显然要有 $n>X$。不妨设 $n\oplus C=qn+X$，分类讨论 $q$ 的取值。

### $q=0$

此时 $n\oplus C=X\Leftrightarrow n=C\oplus X$，于是如果 $(C\oplus X)>X$ 成立，这就是一个合法解。

### $q=1$

此时 $n\oplus C=n+X$。考虑把 $n\oplus C$ 拆成 $n+C-2(n\operatorname{and} C)$，这样就变成了 $C-2(n\operatorname{and} C)=X$。设 $d=C-X$：

- 若 $d$ 是奇数或 $d<0$，则 $q=1$ 的 case 无解。
- 若 $d$ 是非负偶数，但是 $\left(\dfrac{d}{2}\operatorname{and} C\right)\neq \dfrac{d}{2}$，则同样无解。
- 若 $d$ 是非负偶数，且 $\left(\dfrac{d}{2}\operatorname{and} C\right)=\dfrac{d}{2}$，我们令 $n=\left(\dfrac{d}{2}\operatorname{and} C\right)+2^{30}$ 即可。

### $q\geq 2$

我们指出，若上面两种 case 都无解，则这种 case 也无解。

:::info[证明]{open}
反证法，假设 $0\leq q\leq 1$ 的 case 都无解，且 $q=2$ 的 case 有解。很显然 $qn+X=(n\oplus C)\leq n+C$，因此 $C\geq (q-1)n+X>2X$。而注意到 $q=0$ 的 case 无解等价于 $(C\oplus X)\leq X$，这和 $C>2X$ 矛盾。$\Box$
:::

---

按照上述分类讨论直接实现即可，时间复杂度 $\mathcal{O}(T)$。

:::success[代码]
```cpp
#include <bits/stdc++.h>

using namespace std;

#define lowbit(x) ((x) & -(x))
typedef long long ll;
typedef pair<int, int> pii;

template<typename T> inline void chk_min(T &x, T y) { x = min(x, y); }
template<typename T> inline void chk_max(T &x, T y) { x = max(x, y); }

int T, c, x;

int main() {
    ios::sync_with_stdio(0), cin.tie(0);
    cin >> T;
    while (T--) {
    	cin >> c >> x;
    	int n = c ^ x;
    	if (n > x) { cout << n << '\n'; continue; }
    	int d = c - x;
    	if (d >= 0 && (~d & 1)) {
    		d >>= 1;
    		if ((d & c) == d) cout << (d | (1ll << 30)) << '\n';
    		else cout << "-1\n";
    	} else cout << "-1\n";
    }
    return 0;
}
```
:::

---

### 题解 2：ARC208C - Mod of XOR

- 作者：ZnPdCo（UID 560700）
- 发布时间：2025-10-13 16:09
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/iyx4ojv4

套路地，将模运算改写：

$$
n\oplus C=kn+X
$$

- 当 $k=0$ 时，有 $n\oplus C=X$，如果 $X < C\oplus X$，构造 $n=C\oplus X$ 即可满足条件。
- 当 $k=1$ 时，有 $n\oplus C=n+X$，将异或运算改写为 $n+C-2(n\& C)=n+X$，转化后就是 $n\&C=(C-X)/2$，此时如果 $C-X$ 是偶数，且 $C$ 是 $(C-X)/2$ 的超集，即可构造 $n=2^{50}+(C-X)/2$ 满足条件。这里需要加上一个很大的幂是为了使得 $X<n$。
- 当 $k\ge 2$ 时，有 $k-1\ge 1$，因为 $C-X=(k-1)n+2(n\& C)$，所以 $C-X\ge n$，同时因为取模，我们显然要求 $n>X$，所以有 $C-X\ge n>X$，即 $C>2X$，此时 $C$ 最高位一定比 $X$ 高，那么 $C\oplus X$ 的最高位一定也比 $X$ 高，那么显然就有 $X<C\oplus X$，用 $n=C\oplus X$ 的构造即可满足条件。

```cpp
#include <bits/stdc++.h>
using ll = long long;
using namespace std;
int T;
ll C, X;
void solve() {
    cin >> C >> X;
    if (X < (C ^ X)) cout << (C ^ X) << endl;
    else if (C >= X && (C - X) % 2 == 0 && (C | ((C - X) / 2)) == C) cout << ((C - X) / 2) + (1ll << 50) << endl;
    else cout << -1 << endl;
}
int main() {
    cin >> T;
    while (T--) solve();
}
```

---

### 题解 3：题解：AT_arc208_c [ARC208C] Mod of XOR

- 作者：Tiger_Rory（UID 680295）
- 发布时间：2026-07-02 20:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/15otln1o

首先把题目转化为 $(n \oplus C) = kn+X$，并且容易发现 $n > X$，然后对 $k$ 进行分类讨论：

- $k=0$，则 $n\oplus C = X$，根据异或运算的性质得到 $n = C\oplus X$，只要 $n > X$ 就有解。
- $k=1$，则 $n\oplus C = n + X$。直接构造很困难。但是注意到加法和异或的差异在于异或是不进位加法，于是 $n\oplus C=n+C-2n \operatorname{and} C$，即 $X = C - 2n \operatorname{and} C$，移项得 $n \operatorname{and} C=\frac{C-X}{2}$。由于与运算只会让数值二进制下 $1$ 的数量变小，所以不妨构造 $n=\frac{C-X}{2}$，由于 $n > X$，需要给 $n$ 加上一个 $2$ 的大指数幂。可以证明此时必然满足前提条件 $n < n \oplus C < 2n$，因为 $n$ 一定大于 $2^{30}$。

- $k>1$，猜测无解。怎么证明呢？考虑反证法。首先，此时 $k$ 等于 $0$ 或 $1$ 则必然无解。接着假设存在 $k=i$ 满足题设，则有 $in+X=n \oplus C\le n+C$，可得 $n(i-1)\le C-X$。因为 $i>1$，所以 $n(i-1)>X$，于是有 $C>2X$，可以得到 $C,X$ 二进制下从高往低比较最高位不同，即 $C\oplus X>X$。因为 $k=0$ 题设不成立，则 $C \oplus X \le X$，矛盾了，所以先前的假设不成立，$k>1$ 时无解。

那么我们做完了本题，酣畅淋漓。

感谢模拟赛出题人 [biyi_mouse](https://www.luogu.com.cn/user/574849) 把本题加入了模拟赛，讲题人 [hcj2010](https://www.luogu.com.cn/user/675699) 提供详细证明，机房其他同学 [shellyang2023](https://www.luogu.com.cn/user/1032105)，[Atserckcn](https://www.luogu.com.cn/user/1065071)，[Xuanxuanmeow](https://www.luogu.com.cn/user/645342)，[WaveAkira](https://www.luogu.com.cn/user/932102) 对前提条件的补充与解答。

---

### 题解 4：题解：AT_arc208_c [ARC208C] Mod of XOR

- 作者：Qiuliyang（UID 1303297）
- 发布时间：2026-08-19 14:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kr777r7x

# 题解：AT_arc208_c [ARC208C] Mod of XOR

另一种思路。

## 思路

模拟赛场切了，好耶。

去掉取模，变为 $n \oplus c = kn + x$。

然后我们声称 $k$ 取 $0/1$ 时有解就有解，否则无解。

:::success[证明]
用反证法，假设存在 $k \ge 2$ 且有解。

则 $kn+x = n \oplus c \le n+c$。

即 $kn+x \le n+c$。

移项合并：$(k-1)n+x \le c$。

因为 $k \ge 2$，所以 $(k-1)n \ge n > x$。

那么这就有问题了，既然代入回去是 $2x \le c$，那么 $k = 0$ 时就应该是有解的。

更具体一点：

因为 $k=0$ 时有解要满足 $x \oplus c > x$。

所以 $x \oplus c > c-x > x$，也就是 $2x < c$。
:::

$k$ 取 $0$ 时有解需要满足：$x \oplus c > x$，然后 $n \gets x \oplus c$。正确性是显然的。

$k$ 取 $1$ 时需要满足：$n \oplus c = n + x$。

但是我们不会 $a \oplus b = a+b-2(a \operatorname{and} b)$ 的异或等式怎么办？

我们先考虑移项 $n \oplus c - x = n$。

然后就是是可行性 dp 啦。

我们考虑从低到高枚举 $n$ 在二进制下的每一位取 $0$ 或 $1$ 行不行。

具体来说设 $f_{i,0/1}$ 表示 dp 到第 $i$ 位，以及是否需要借位。

转移就是枚举每一位取 $0/1$，然后计算出**这一位上的** $n \oplus c$，再根据 $x,n$ 反推出这一位和上一位是否有进位。

这个转移略微有点小复杂，打个表即可。

:::info[表]
$now,lst$ 分别表示这一位和上一位需不需要借位。

|$n \oplus c$|$x$|$n$|$now$|$lst$|
|:--------:|:-:|:-:|:---:|:---:|
|     $1$     | $1$ | $1$  |   $1$  |  $1$   |
|     $1$     | $1$ | $0$  |  $0$   |   $0$  |
|     $1$     | $0$  |  $1$ |  $0$   |  $0$   |
|    $1$      | $0$  | $0$  |  $0$   |   $1$  |
|     $0$     | $1$  | $1$  |  $1$   |  $0$   |
|     $0$     | $1$  |  $0$ |  $1$   |   $1$  |
|      $0$    | $0$ | $1$  | $1$    |  $1$   |
|    $0$     |  $0$ | $0$  |  $0$   |  $0$   |

:::

然后再开一个数组记录一下 $f_{i,0/1}$ 对应的方案即可，最后记得加上一个足够大的 $2$ 的正整数次幂，代码里加的是 $2^{32}$。

## AC code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int t,c,x,a[32],b[32],f[32][2],ans[32][2];
void cf(int tmp,int *a)
{
	int cnt = 0;
	while(tmp)
	{
		a[++cnt] = tmp % 2;
		tmp /= 2;
	}
//	for(int i = 1; i <= cnt; i++) cout << a[i] << " ";
//	cout << endl;
//	reverse(a + 1,a + cnt + 1);
}
pair<int,int> get(int a,int b,int c)
{
	if(a == 1 && b == 1 && c == 1) return {1,1};
	if(a == 1 && b == 1 && c == 0) return {0,0};
	if(a == 1 && b == 0 && c == 1) return {0,0};
	if(a == 1 && b == 0 && c == 0) return {0,1};
	if(a == 0 && b == 1 && c == 1) return {1,0};
	if(a == 0 && b == 1 && c == 0) return {1,1};
	if(a == 0 && b == 0 && c == 1) return {1,1};
	if(a == 0 && b == 0 && c == 0) return {0,0};
	return {-1,-1};
}
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cin >> t;
	while(t--)
	{
		cin >> c >> x;
		if((c^x) > x) cout << (c^x) << '\n';
		else
		{
			memset(a,0,sizeof(a));
			memset(b,0,sizeof(b));
			cf(c,a);
			cf(x,b);
			memset(f,0,sizeof(f));
			f[0][0] = true;
			int p = 1;
//			for(int i = 8; i >= 1; i--) cout << a[i];
//			cout << endl;
//			for(int i = 8; i >= 1; i--) cout << b[i];
//			cout << endl;
			for(int i = 1; i < 32; i++)
			{
				//try 1
				pair<int,int> now = get(1^a[i],b[i],1);
				f[i][now.first] |= f[i-1][now.second];
				if(f[i-1][now.second]) ans[i][now.first] = p + ans[i-1][now.second];
				//try 0
				now = get(0ll^a[i],b[i],0ll);
				f[i][now.first] |= f[i-1][now.second];
				if(f[i-1][now.second]) ans[i][now.first] = ans[i-1][now.second];
				//updata
				p *= 2;
			}
			if(f[31][0]) cout << p+ans[31][0] << '\n';
			else if(f[31][1]) cout << p+ans[31][1] << '\n';
			else cout << -1 << '\n';
		}
	}
	return 0;
}
```

---

### 题解 5：题解：AT_arc208_c [ARC208C] Mod of XOR

- 作者：Eddie08012026（UID 958228）
- 发布时间：2025-12-12 21:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/c6z5vhtp

## 分析
这是大佬学长给我们拉的题，顺便写篇题解记录一下。

问题即为：求一个 $n>x$，使 $n \oplus c = qn + x$。

讨论 $q$。

1. $q=0$ 时，$n=c\oplus x$，判一下 $n$ 是否大于 $x$，是则是一个合法解。

2. $q=1$ 时，$n\oplus c = n + x$，$n\oplus c=n+c-2(n\&c)$，则有 $c-2(n\&c)=x$，$n\&c=\frac{c-x}{2}$，令 $d=c-x$。
    - $2\nmid d$ 或 $d<0$，则此方案无解。
    - $d$ 非负偶数，但 $\frac{d}{2}\& c\ne \frac{d}{2}$，则一个数与 $c$ 不可能等于 $\frac{d}{2}$，则此方案无解。
    - 非以上可能，令 $n=\frac{d}{2}\& c+2^{30}$ 即可。

3. $q\geq 2$，可以证明若以上两种情况无解即无解：

    我们反证，若 $q\geq 2$ 的情况有解，则有 $n \oplus c = qn + x\space(q\geq 2)\le n+c$，则有 $c \geq (q-1)n +x\geq 2\times x$，由 $q=0$ 的情况可知，$c\oplus x\le x$，与 $2\times x\le c$ 不符，矛盾。

---

### 题解 6：[ARC208C] Mod of XOR 题解

- 作者：linjunye（UID 745970）
- 发布时间：2025-10-17 17:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2p9rb6z2

我尽量讲得易懂一点。

首先很显然，$x\oplus C$ 是可能的一个解，我们可以提前 check。

有位运算，有取模，这很难转换，于是我们尝试从“异或之后的结果与原数的关系”下手。

我们开始分类讨论。

第一种：$n$ 最高位大于等于 $C$ 最高位。

这时候你发现 $n\oplus C$ 一定小于 $2n$。如果 $n\oplus C<n$，那么 $n=x\oplus C$ 就是可能的解；否则我们可以把 $(n\oplus C)\bmod n$ 变成 $(n\oplus C)-n$，然后我们再把 $n\oplus C-n$ 变成 $n+C-2(n
\text{ and }C))-n$ 即 $C-2(n
\text{ and }C)$。因此我们可以得到 $n\ \text{and}\ C=\frac{C-x}{2}$。这个时候，如果 $C<x$ 或者 $C-x$ 为奇数或者 $\frac{C-x}{2}$ 不是 $C$ 的二进制子集，$n$ 就无解。

否则，为了确保 $n$ 最高位大于等于 $C$ 最高位，我们可以构造 $n=\frac{C-x}{2}+2^W$。这里 $W$ 取到 $30$ 以上应该都行，我取到了 $50$。

接下来我们讨论 $n$ 最高位低于 $C$ 最高位。

这时候你发现 $n\oplus C$ 一定大于等于 $2n$，有什么用吗？好像没用。

似乎没有进展了。我们换一种方向思考：我们能不能根据上面讨论出来的无解情况，继续尝试构造有解情况？

首先是 $C<x$。显然 $n<C$，所以 $(n\oplus C)\bmod n$ 必定比 $n$ 小，所以当 $C<x$ 时必定无解。

好像没什么思路了……唉，我们能不能暴力算同余方程？

为什么上面没有想到呢？因为上面的性质太直接了，导致我们直接错过了往同余去想的情况。但是没关系，因为上面的推导在这时候会发挥一些作用的。

我们列出式子：$(n\oplus C)\bmod n=x$。

然后根据上面的想法，把 $n\oplus C$ 拆掉：$(n+C-2(n
\text{ and }C))\bmod n=x$。

把 $n$ 去掉：$(C-2(n
\text{ and }C))\bmod n=x$。

移项：$(n
\text{ and }C)\bmod n=\frac{C-x}{2}$。

$C<x$ 我们已经判断掉了。

你发现它还是需要满足上面的关系：$C-x$ 是奇数，$\frac{C-x}{2}$ 是 $C$ 的二进制子集。

所以 $n$ 最高位小于 $C$ 最高位的构造并不能“根据上面分类讨论出来的无解情况，构造有解情况”。

所以只需尝试构造 $n=x\oplus C$ 和 $n=\frac{C-x}{2}+2^W$。

注意构造 $x\oplus C$ 的优先级高于我们所判断的一切。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
mt19937 rnd(chrono::system_clock::now().time_since_epoch().count());
const int N=1000010;
int x,c;
bool chk(int n){if(!n)return false;return (n^c)%n==x;}
void solve(){
	cin>>c>>x;
	if(chk(c^x)){
		cout<<(c^x)<<"\n";
		return;
	}
	if(c<x){
		cout<<"-1\n";
		return;
	}
	int d=(c-x)/2;
	if(chk((1ll<<50)+(d&c))){//这里没有判断子集关系等关系，因为如果满足就一定合法，不满足也不影响它无解。
		cout<<(1ll<<50)+(d&c)<<"\n";
		return;
	}
	cout<<"-1\n";
    return;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
    int Tc=1;
    cin>>Tc;
    while(Tc--)solve();
	return 0;
}
/*

*/
```

---

### 题解 7：arc208c

- 作者：__Inv_day_in_R__（UID 774202）
- 发布时间：2025-10-14 10:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/d3u92bta

给定两个数 $X$ 和 $C$，要我们求出满足 $n\oplus C\equiv X\pmod n$ 的一个 $n$，先改写式子为 $n\oplus C=q\cdot n+X$（其中 $q\ge0$ 且 $0\le X<n$）。

接下来需要分类讨论：
- 若 $q=0$：\
   此时：$n\oplus C=X$，即 $n=X\oplus C$。
   
   构造出的 $n$ 只需满足 $n>X$ 即可。
- 若 $q=1$：\
   此时：$n\oplus C=n+X$。

   众所周知，$n\oplus C=(n\vee C)-(n\wedge C)$ 且 $n\vee C=n+C-(n\wedge C)$。
   
   带入化简得：
   
   $n\oplus C=n+C-2\cdot(n\wedge C)$

   $C-2\cdot(n\wedge C)=X$

   $n\wedge C=\frac{C-X}{2}$

   显然，当且仅当满足以下条件时等式成立：（令 $D=\frac{C-X}2$）
   * $D$ 为正整数，即 $C-X\equiv0\pmod2$ 且 $C>X$。
   * $D\wedge C=D$
     
   构造 $n=2^{30}+D$ 即可。
- 若 $q\ge 2$：\
   此时：$2n+X\le n+C$，即 $n\le C-X$。
   
   因为 $X<n$，故 $C>2x$。

   若存在 $q\ge 2$ 的解 $n$，则构造 $n_0=X\oplus C$，需证明 $n_0$ 是满足 $q=0$ 的解，即证明 $n_0>X$。

   * 由 $n_0=X\oplus C$，可得 $X=n_0\oplus C$
   * 因为 $n_0=X\oplus C\le X$，所以 $X=n_0\oplus C\ge|n_0-C|$。\
     结合 $n\le C-X$，即 $X\le C-n$，可得：\
     $|C-n_0|\le X\le C-n$，不难看出：$n_0\ge n>X$
     
   故无需考虑 $q\ge2$ 的情况。

代码：
```cpp
void solve(){
	int C,X;
	cin>>C>>X;
	int n0=X^C;
	if(n0>X){
		cout<<n0<<'\n';
		return;
	}
	if(X>C){
		cout<<"-1\n";
		return;
	}
	int diff=C-X;
	if(diff%2!=0){
		cout<<"-1\n";
		return;
	}
	int D=diff/2;
	if((D&C)!=D){
		cout<<"-1\n";
		return;
	}
	int n=D|(1ll<<30);
	cout<<n<<'\n';
}
```

---

### 题解 8：题解：AT_arc208_c [ARC208C] Mod of XOR

- 作者：SFlyAer（UID 489890）
- 发布时间：2025-10-16 08:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ekz4kzr4

$n\oplus c=x+kn$。

- $k=0$。则 $c\oplus n=x$，$n=x\oplus c$。在 $x<n$ 成立。

- $k=1$。则 $c\oplus n=x+n$。$\oplus$ 本质是什么？就是对于 $c,n$ 都有的位 $i$，给 $n$ 的值 $-2^i$，对于 $c$ 有 $n$ 没有的，加 $2^i$。最终贡献和要等于 $x$。因为 $n$ 是任意的，那么问题变成，$c$ 中的位加 $\pm 2^i$，能不能组成 $x$。显然 $c\ge x$。并且 $c-x$ 就是两倍减去的总和。那么除以 $2$，看是不是被 $c$ 包含就可以了。$n$ 不够大的时候加一个 $2^{40}$。

- $k=2$。则 $c\oplus n=x+2n$。因为 $c\oplus n\le c+n$，则 $x+2n\le c+n$，也就是 $x+n\le c$。因为 $x<n$，所以 $2n<c$。$c$ 会比 $x$ 多出一个高位，一定有 $k=0$ 中的 $n=x\oplus c$ 可行。那么 $k\ge 2$ 不需要考虑。

---

### 题解 9：不对，根本就没有这种做法

- 作者：ExCh_dd2014_Gcdunk（UID 1473762）
- 发布时间：2026-09-27 21:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fxzstont

题意不赘述。

注意到 $n$ 的上界很大，肯定可能会放一个很高的位来满足什么条件。枚举是否加一个高位。

然后我们配低位，三个经典位运算运算显然可能有，如果是减几倍的 $C\oplus X,C\operatorname{and} X,C\operatorname{or} X$ 或者加 $>1$ 倍显然没有任何道理的，所以我们只加 $0\sim 1$ 倍。

然后由于加法和这三则运算都有加二分之几倍这种关系，枚举 $\frac{f}{2},\frac{g}{2}$ 为 $C,X$ 的系数，显然可能为负，所以我们考虑枚举 $f,g$ 从 $-4\sim 4$ 即可，由于只有一个异或，猜测 $|\frac{f}{2}|$ 与 $|\frac{g}{2}|$ 不超过 $2$。

暴力枚举即可。

::::info[code]
```cpp
// a(C^X)+b(C|X)+c(C&X)+x2^d+fC+gX
#include<bits/stdc++.h>
using namespace std;
#define int long long
void solve()
{
    int C,X;
    cin>>C>>X;
    for(int a=0;a<=1;a++)
    {
	    for(int b=0;b<=1;b++)
	    {
	        for(int c=0;c<=1;c++)
	        {
	            for(int f=-4;f<=4;f++)
	            {
	                for(int g=-4;g<=4;g++)
	                {
	                    for(int x=0;x<=1;x++)
	                    {
	                        int n=a*(C^X)+b*(C|X)+c*(C&X)+x*(1ll<<40)+f*C/2.0+g*X/2.0;
			                if(1<=n&&n<(1ll<<60)&&(n^C)%n==X)
			                {
			                    cout<<n<<'\n';
			                    return;
			                }
						}
	                }
	        	}
	        }
	    }
	}
    cout<<"-1\n";
}
signed main()
{
    int _;
    cin>>_;
    while(_--)solve();
}
```

---

### 题解 10：题解：AT_arc208_c [ARC208C] Mod of XOR

- 作者：Austin0116（UID 760134）
- 发布时间：2025-12-13 16:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rrml46tu

# 分析
首先含有 $\text{mod}$ 的式子不好看，我们考虑改变成不带 $\text{mod}$ 的等式，就是 $n \oplus C=qn+X$，考虑对 $q$ 分类讨论。

> $q=0$

此时 $n = X \oplus C$，只需要判断 $n$ 是否大于 $X$ 即可。

> $q=1$

此时原式变为 $n \oplus C=n+X$。$\oplus$ 不好统计， $n \oplus C$ 就变成 $n+C-2(n \& C)=n+X$，$n\&C=\frac{X-C}{2}$，判断右式为正整数即可，因为可以将 $n$ 或上 $2^{40}$，这样 $n$ 一定大于 $X$。

> $q \ge 2$

此时 $n \oplus C =qn+X$。

使用反证法，若 $n$ 有解，且 $q=0$ 和 $q=1$ 无解，因为 $n \oplus C \le n+C$，所以 $qn+X \le n+C$，$(q-1)n+X \le C$，因为 $q-1 \ge 0$，$n \ge X$，所以 $2X \le C$。由 $q=0$ 可得，$X \oplus C \le X$。若 $C \ge 2X$，设 $X$ 最高位为第 $k$ 位，则 $C$ 必定有第 $l > k$ 位是 $1$，则 $X \oplus C \ge C$，因为 $C > X$，所以 $X \oplus C > X$，与 $q=0$ 情况不符，故当 $q=0$ 或 $q=1$ 无解时，$q=2$ 也无解。
# 代码
按照上文模拟即可。

---

### 题解 11：题解：AT_arc208_c [ARC208C] Mod of XOR

- 作者：Ice_lift（UID 857626）
- 发布时间：2025-10-16 16:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pd21apyr

神秘小构造。

观察式子 $(n \oplus c) \bmod n = x $，左部仅可能为：$n \oplus c$ 或 $n \oplus c - n$。

所以可以考虑 $n$ 是否取模。

1. 若不取模，则 $n \oplus c < n$，则 $n \oplus c = x$，即 $n = x \oplus c$，于是若 $x \oplus c > x$ 时，$n$ 必定有解。
2. 若取模，则 $n \oplus c = n + x$，考虑解这个方程。


  异或等于二进制不进位加法。注意到等式两侧为异或和加法。可以从进位角度思考。


因为 $a \oplus b \le a + b$，则 $c < x$ 时必定无解。

否则，考虑构造一个 $n \oplus c = n + x$ 的 $n$。

因为加法存在进位，于是从低位往高位考虑。

记 $f(x, i)$ 表示 $x$ 二进制中第 $i$ 位的数字。

若当前的 $f(n + x, i) \ne f(n \oplus c, i)$，那么 $n$ 这一位取任何值都不能使等式成立。

否则，考虑 $f(n + x, i)$ 的值。

若为 $0$，不能发生进位，无法影响到下一位。

若为 $1$，当 $f(n + x, i + 1) \ne f(n \oplus c, i + 1)$，$n$ 的第 $i$ 位取 $1$ 能够使第 $i + 1$ 位合法，否则取 $0$。

处理完所有位数后，可能存在 $n < x$ 的情况，此时 $n$ 加上 $2^{35}$ 后对方程的成立不会有影响，所以可以构造出一个合法的 $n$。



:::info[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 10;
typedef long long ll;
typedef pair<int, int> pi;
#define endl '\n'
bool check (ll n, int x, int c) {
	return (n ^ c) % n == x;
}

signed main() {
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	int t;
	cin >> t;
	while (t --) {
		int x, c;
		cin >> c >> x;
		if ((x ^ c) > x) {
			cout << (x ^ c) << endl;
		} else {
			if (c < x) { // n ^ c <= n + c -> n + c <= n + x -> 无解 
				cout << -1 << endl;
			} else { // n ^ c = x + n
				ll n = (1ll << 35);
				bool flag = 1;
				for (int i = 0; i < 30; i ++) {
					int v1 = (c >> i & 1), v2 = (x >> i & 1);
					int u1 = (c >> (i + 1) & 1), u2 = (x >> (i + 1) & 1);
					if (v1 != v2) {
						flag = 0;
						break;
					}
					if (v1) {
						if (u1 != u2) n += (1 << i), x += (1 << i + 1); // 加法进位 
					}
				}
//				cout << check(n, x, c) << endl;
				if(flag) cout << n << endl;
				else cout << -1 << endl;
			}
		}
	}
	return 0;
}

```
:::

---

### 题解 12：题解：AT_arc208_c [ARC208C] Mod of XOR

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2025-10-16 11:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/g21nl7ht

找到 $(n\oplus C)\bmod n=X$，其实就是找到 $n\oplus C=qn+X$。需要满足 $n\gt X$ 且 $q\geq 0$。

我们先做两种简单的情况：$q=0$ 和 $q=1$。

$q=0$ 时，$n\oplus C=X$，则 $n=C\oplus X$。如果 $C\oplus X\gt X$ 则这是一个可行解。

$q=1$ 时，$n\oplus C=n+X$，由于 $a\oplus b=a+b-2(a\operatorname{and} b)$，所以 $n+C-2(n\operatorname{and}C)=n+X$，解得到 $n\operatorname{and}C=\frac{C-X}{2}$。当 $C\geq X$ 且 $C-X$ 是偶数的时候，我们可以构造 $n=2^{30}+\frac{C-X}{2}$。就是低位设为 $\frac{C-X}{2}$ 然后来一个很高的位以保证 $n\gt X$。如果这个解成立也可以判掉，否则 $q=1$ 的时候是无解的。

而如果 $q\geq 2$，我们总是可以通过，挑一个很高的位加上去，来凑出 $q=1$ 的解。所以 $q\geq 2$ 总能被转化到 $q=1$。

---

