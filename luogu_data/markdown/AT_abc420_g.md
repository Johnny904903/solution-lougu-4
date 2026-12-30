# AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 难度：提高+/省选−（difficulty=4）
- 标签：数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc420_g

## 题目描述

给定一个整数 $X$。

求出所有整数 $n$，使得 $\sqrt{n^2+n+X}$ 是整数。

## 输入格式

输入从标准输入读取，格式如下：

> $X$

## 输出格式

设 $N_1,N_2,\ldots,N_K$ 为所有满足条件的整数 $n$，按升序排列（$K$ 为满足条件的 $n$ 的个数）。请按如下格式输出：

> $K$
>
> $N_1$ $N_2$ $\ldots$ $N_K$

## 样例

### 样例输入 #1

```text
4
```

### 样例输出 #1

```text
4
-4 -1 0 3
```

### 样例输入 #2

```text
-10000
```

### 样例输出 #2

```text
8
-10001 -773 -593 -101 100 592 772 10000
```

### 样例输入 #3

```text
20250824
```

### 样例输出 #3

```text
8
-20250824 -4050164 -13304 -884 883 13303 4050163 20250823
```

## 提示

### 样例解释 1

有四个整数 $n$ 使得 $\sqrt{n^2+n+4}$ 是整数：$n=-4,-1,0,3$。

### 数据范围

- $-10^{14} \le X \le 10^{14}$
- 输入值为整数。

由 ChatGPT 4.1 翻译

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：Rigel（UID 602458）
- 发布时间：2025-08-25 16:43
- 点赞：25
- 原文链接：https://www.luogu.com.cn/article/tv8pzm90

## 思路

数学题。

设 $N^2 + N + X = (N + a)^2$，则：

$\begin{aligned}
N^2 + N + X&=N^2 + 2aN + a^2\\
N + X &= 2aN + a^2\\
(2a - 1) N &= X - a^2\\
N &= \dfrac{X - a^2}{2a - 1}.
\end{aligned}$

枚举 $a$ 从 $-\sqrt{2\lvert X \rvert + 1}$ 至 $\sqrt{2\lvert X \rvert + 1}$，判断 $(X - a^2) \bmod (2a - 1)$ 是否为 $0$，并记录满足条件的 $N$。

---

接下来是 $a$ 的取值范围[^1]的证明。

首先 $a = -N \pm \sqrt{N^2 + N + X}$。

$N > 0$ 时，取 $a = -N + \sqrt{N^2 + N + X}$。

则 $a = \sqrt{N^2 + N + X} - \sqrt{N^2}$。

当 $a > 0$ 时，显然有 $a \leq \sqrt{N+X}$ [^2]。

当 $a < 0$ 时，$-a = \sqrt{N^2} - \sqrt{N^2 + N + X}$。

我们将式子写成 $ -a = \sqrt{N^2 + N + X + (-N - X)} - \sqrt{N^2 + N + X}$。

显然有 $-a \leq \sqrt{-N - X}$。

综上，$\lvert a \rvert \leq \sqrt{\lvert N + X \rvert} \leq \sqrt{\lvert N \rvert + \lvert X \rvert}$。

可以证明 $\lvert N \rvert \leq \lvert X \rvert+1$。

因此 $\lvert a \rvert\leq \sqrt{2\lvert X \rvert + 1}$，即 $a \in [-\sqrt{2\lvert X \rvert + 1},\sqrt{2\lvert X \rvert + 1}]$。

$N < 0$ 时，取 $a = −N - \sqrt{ N^2 + N + X }$。

则 $-a = \sqrt{N^2 + N + X} - \sqrt{N^2}$。


同样可以得出 $a \in [-\sqrt{2\lvert X \rvert + 1},\sqrt{2\lvert X \rvert + 1}]$。**证毕**。

---

upd 2025.08.28：

枚举 $a \in [-\sqrt{\lvert X \rvert} - 1,\sqrt{\lvert X \rvert} + 1]$ 可以通过本题。

但枚举 $a \in [-\sqrt{2\lvert X \rvert + 1},\sqrt{2\lvert X \rvert + 1}]$ 必然能求出所有解。

---

upd 2025.08.31：

考虑到开根可能存在精度问题，笔者将：

```cpp
for(int i=ceil(-sqrtl(X*2+1));i*i<=X*2+1;i++){
	if((x-i*i)%(i*2-1)==0){
		ans[++tot]=(x-i*i)/(i*2-1);
	}
}
```

改成了：

```cpp
for(int i=ceil(-sqrtl(X*2+1))-1;;i++){
	if(i>0&&i*i>X*2+1)break;
	if((x-i*i)%(i*2-1)==0){
		ans[++tot]=(x-i*i)/(i*2-1);
	}
}
```

从而规避了精度问题。

## Code 

```cpp
#include<bits/stdc++.h>
#define int long long

const int N=1.5e7+10;

using namespace std;

int x;

int tot,ans[N];

inline int read(){
	int ret=0,f=1;char ch=getchar();
	while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
	while(ch>='0'&&ch<='9')ret=ret*10+(ch&15),ch=getchar();
	return ret*f;
}

signed main(){
	x=read();
	int X=abs(x);
	for(int i=ceil(-sqrtl(X*2+1))-1;;i++){
		if(i>0&&i*i>X*2+1)break;
		if((x-i*i)%(i*2-1)==0){
			ans[++tot]=(x-i*i)/(i*2-1);
		}
	}
	sort(ans+1,ans+tot+1);
	tot=unique(ans+1,ans+tot+1)-ans-1;
	printf("%lld\n",tot);
	for(int i=1;i<=tot;i++)printf("%lld ",ans[i]);
	printf("\n");
	return 0;
}
```

[^1]:枚举该范围内的 $a$ 即可求出所有符合条件的 $N$，并非所有 $a$ 都在该范围内。

[^2]:当 $A,B > 0$ 时，$\sqrt{A+B} - \sqrt{A} \leq \sqrt{B}$。

---

### 题解 2：题解：AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：jokersen（UID 1602807）
- 发布时间：2025-08-25 16:30
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/mvk0s8p8

第一次场切 G（不过没做出 F）。

好像这次 G 题确实比 F 水？

---
题意非常简洁，显然要推式子。

不妨设 $\sqrt{n^2+n+X}=k$。

于是：
$$n^2+n+X=k^2$$
因为其中 $X$ 是不变量，所以单独将它移到一边。
$$n^2+n-k^2=-X$$
考虑将左边变成 $ab+c$ 的形式：
$$(n+\dfrac{1}{2})^2-\dfrac{1}{4}-k^2=-X\text{(配方)}$$
$$(n+k+\dfrac{1}{2})(n-k+\dfrac{1}{2})-\dfrac{1}{4}=-X\text{(平方差)}$$
将常数 $\dfrac{1}{4}$ 移到对面：
$$(n+k+\dfrac{1}{2})(n-k+\dfrac{1}{2})=\dfrac{1}{4}-X$$
这个式子有分数不好处理，考虑整体 $\times 4$。
$$(2n+2k+1)(2n-2k+1)=1-4X$$
枚举 $1-4X$ 的因数再验证满不满足左边的形式即可，注意加上负数。

时间复杂度 $\mathcal O(\sqrt{|X|})$。

**[Code](https://atcoder.jp/contests/abc420/submissions/68777045)**。

---

### 题解 3：题解：AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：wzhm54nr（UID 1071328）
- 发布时间：2025-08-25 17:32
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/nummgque

好简单的 G！

# 题面
给你一个 $x$，求出所有使得 $\sqrt{n^2+n+x}\in\mathbb Z$ 的整数 $n$。
# 题解
设 $m=\sqrt {n^2+n+x}$，然后推一波式子：  
$m^2=n^2+n+x$  
$(m-n)(m+n)=n+x$  
设 $d=m-n$，继续推式子：  
$d(2n+d)=n+x$  
$2nd+d^2=n+x$  
$n=\frac{x-d^2}{2d-1}$。

所以，$n\in\mathbb Z$ 当且仅当 $2d-1|x-d^2$。其实不用一个一个枚举 $d$，因为分子的绝对值必须大于等于分母，所以 $d$ 大概在 $-\sqrt x$ 到 $\sqrt x$ 之间，保险起见可以多枚举几个。最后需要记得去重，然后排序，输出就做完了。代码就不放了。

---

### 题解 4：题解：AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：lemon_rain（UID 1014163）
- 发布时间：2026-02-10 22:33
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/eahx6cl9

## 题解
**神秘数学结论题**，大体的思路是不变的，我们来推一下式子，先考虑 $X$ 为正，那么为负同理。要求所有的 $n$ 使得 $\sqrt{n^{2}+n+X}$ 为整数，我们不妨将其记为 $t$，那么有：
$$\Rightarrow n^{2}+n+X=t^{2}$$
我们要使式子是可枚举的，那么左边平方差拆一下变乘积形式：
$$\Rightarrow (n+\frac{1}{2})^{2}-\frac{1}{4}+X=t^{2}$$
$$\Rightarrow (n+\frac{1}{2}+t)(n+\frac{1}{2}-t)=\frac{1}{4}-X$$
$$\Rightarrow (2n+1+2t)(2n+1-2t)=1-4X$$
显然右边是个定值，我们记 $u=2n+1+2t$，$v=2n+1-2t$，那么 $v=\frac{1-4X}{v}$，我们枚举 $u$ 即可，复杂度是 $O(2\sqrt{X})$ 的。**一些说明**，枚举时选择 $t$ 或 $n$ 是不合理的。分析一下，枚举 $n$ 的话就一元二次方程反解出 $t$，判断是否为正整数，不是很优，而且看不出明显的枚举范围。枚举 $t$ 也不是更优的，我们考虑：
$$(n+\frac{1}{2})^{2}=t^{2}+\frac{1}{4}-X \ge 0$$
$$\Rightarrow t^{2}+\frac{1}{4} \ge X$$
那么我们从 $\sqrt{X}$ 开始枚举就行，上界为 $X$，原因如下：
$$\Rightarrow (2n+1+2t)(2n+1-2t)=1-4X$$
保证 $t$ 最大情况下：$u,v$ 分别为 $1,1-4X$，所以：
$$\Rightarrow 4t=1-(1-4X)$$
$$\Rightarrow t=X$$
这里的复杂度是 $O(X-\sqrt{X})$ 的。所以总结一下，枚举 $n$ 的最优复杂度为 $O(\frac{1}{4}(X-\sqrt{X}))$，枚举 $t$ 的复杂度是 $O(X-\sqrt{X})$ 的，均不可行。代码不放了，模拟以上过程就行。

---

### 题解 5：题解 AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：JuRuoOIer（UID 476093）
- 发布时间：2025-08-25 14:46
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/5s72srif

# 题解 AT_abc420_g [ABC420G] sqrt(n²+n+X)

[其他题](https://www.luogu.com.cn/article/9vn403o2)

ABC300 以来第二简单的 G。

如果你的完全平方公式是正常的初中教给你的，那老师应该画图解释过。

于是我们先动用一点（没学过的可能不知道，真的只有一点）初中因式分解题的直觉，式子 $n^2+n+x$ 就可以这样：

$$ \begin{aligned}&n^2+n+x\\=&n^2+2n+1+x-n-1\\=&(n+1)^2+x-n-1\end{aligned}$$

注意到前面一部分已经是个完全平方了，加上后一部分还得是完全平方，这时就用到我刚才说的平方公式图解了。

![](https://cdn.luogu.com.cn/upload/image_hosting/nx2fwb2p.png)

假设加完之后整个式子变为 $n+1+k$ 的平方，画出图之后不难看出来有 $(n+1+k)^2-(n+1)^2=k(n+1)+k(n+1+k)=k^2+2kn+2k$，而这刚好对应刚才我们化出的式子的 $x-n-1$ 这部分。于是有关于 $n$ 的方程 $k^2+2kn+2k=x-n-1$，即 $x=k^2+(2k+1)n+2k+1$，所以 $k$ 只需要枚举到 $\left\lceil\sqrt{|x|}\right\rceil$ ，然后对于每个 $k$ 判断一下这个方程的解是否是整数即可。

最后记得对答案的集合去重排序。复杂度 $O(\sqrt x)$。

```cpp
ll tmp=ceil(sqrt(abs(n))+1e-9);
for(ll i=-tmp;i<=tmp;++i){
	if((n-i*i-2*i-1)%(2*i+1)==0){
		ans[p++]=(n-i*i-2*i-1)/(2*i+1);
	}
}
sort(ans,ans+p);
p=unique(ans,ans+p)-ans;
cout<<p<<endl;
for(int i=0;i<p;i++){
	cout<<ans[i]<<' ';
}
```

---

### 题解 6：题解：AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：IcyDragon（UID 1178907）
- 发布时间：2025-08-25 16:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/re997e51

[官解](https://atcoder.jp/contests/abc420/editorial/13745)讲的就挺不错的。

## 思路

可以发现，这次的 G 比 F 简单多了。

我们推一下原题的式子：

$$
m = \sqrt{n^2+n+X}\\
\rArr m^2 = n^2+n+X\\
\rArr (2m+2n+1)(2m-2n-1) = 4X+1
$$

然后，我们枚举 $4X-1$ 的所有因子即可。

## 代码

[AC 代码](https://atcoder.jp/contests/abc420/submissions/68793978)

```cpp
#include<iostream>
#include<cmath>
#include<set>
using namespace std;

set<__int128> a;
__int128 s;

__int128 f(__int128 x){
	return (x-s/x-2)/4;
}
template <typename Type>
Type read(){
	Type s=0,f=1;
	int c = getchar();
	for(; !isdigit(c); c = getchar()){
		if(c == '-'){
			f = -1;
		}
	}
	for(; isdigit(c); c = getchar()){
		s = s*10+c-'0';
	}
	return s * f;
}
template<typename Type>
void write(Type x){
    if(x < 0){
		putchar('-'),x = -x;
	}
    if(x > 9){
		write(x / 10);
	}
    putchar((x%10)|0x30);
}

int main(){
	__int128 x;
	x = read<__int128>();
	s = 4*x-1;
	for(__int128 i = 1; i*i <= abs(s); i++){
		if(s % i){
			continue;
		}
		a.insert(f(i));
		a.insert(f(-i));
		a.insert(f(s/i));
		a.insert(f(-s/i));
	}
	cout<<a.size()<<'\n';
	for(__int128 v : a){
		write(v);
		putchar(' ');
	}
	return 0;
}
```

---

### 题解 7：题解：AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：XCDRF（UID 685825）
- 发布时间：2025-08-25 10:14
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/a937sq9w

# AT\_abc420\_g \[ABC420G] sqrt(n²+n+X) 题解

[题目链接](https://atcoder.jp/contests/abc420/tasks/abc420_g)

[转至专栏阅读](https://www.luogu.com.cn/article/a937sq9w)

## 解题思路

设 $\sqrt{n²+n+X}$ 的值为 $m$ (其中 $m \ge 0$)，那么题目的条件可以写成一个方程：
$$n^2 + n + X = m^2$$

将等式两边同乘 $4$ 得：

$$4n^2 + 4n + 4X = 4m^2$$

配方得：
$$(4n^2 + 4n + 1) - 1 + 4X = 4m^2$$
$$(2n+1)^2 - 1 + 4X = (2m)^2$$
$$(2m)^2 - (2n+1)^2 = 4X - 1$$

将左边用平方差展开得：
$$(2m - (2n+1))(2m + (2n+1)) = 4X - 1$$

令 $d_1 = 2m - (2n+1),d_2 = 2m + (2n+1)$。由于 $n$ 和 $m$ 都是整数，所以 $d_1$ 和 $d_2$ 也必须是整数。这说明 $d_1$ 和 $d_2$ 必须是 $4X-1$ 的一对整数因子。

将定义 $d_1$ 和 $d_2$ 的两个式子相减得：
$$d_2 - d_1 = (2m + 2n + 1) - (2m - 2n - 1) = 4n + 2$$
相加得：
$$d_1 + d_2 = (2m - 2n - 1) + (2m + 2n + 1) = 4m$$

解得：
$n = \frac{d_2 - d_1 - 2}{4},m=\frac{d_1 + d_2}{4}$

为了让 $n,m$ 都是整数，$d_2 - d_1 - 2$ 和 $d_1 + d_2$ 都必须是 $4$ 的倍数。

因为 $d_1 \cdot d_2 = 4X - 1$，是奇数，所以只要保证 $d_1 + d_2$ 是 $4$ 的倍数，$d_2 - d_1 - 2$ 就是 $4$ 的倍数。

综上，我们需要枚举 $4X - 1$ 的每一对因子，检查他们的和能否被 $4$ 整除，然后算出所有 $n$，去重后输出。

时间复杂度 $O(\sqrt{|X|})$。

## 参考代码

```cpp
#include<iostream>
#include<set>
#define int long long 
using namespace std;
int x;
set<int> ans;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>x;
	int d=4*x-1,p=abs(d);
	for(int i=1;i*i<=p;i++){
		if(p%i==0){
			int j=p/i;
			if(d>0){
				if((i+j)%4==0){
					ans.insert((j-i-2)/4);
					ans.insert((i-j-2)/4);
				}
			}
			else{
				if((j-i)%4==0){
					ans.insert((j+i-2)/4);
					ans.insert((-i-j-2)/4);
				}
			}
		}
	}
	cout<<ans.size()<<'\n';
	for(int i:ans) cout<<i<<' ';
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc420/submissions/68796121)

---

### 题解 8：题解：AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：沃若（UID 55572）
- 发布时间：2025-08-25 14:51
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/khehpj5o

## ABC 420 G - sqrt(n²+n+X)

### 题目大意

给定整数 $X$，求所有能让 $\sqrt{n^2 + n + X}$ 为整数的 $n$。

### 题目标签

- 数学

### 题解

设 $n + k = \sqrt{n^2 + n + X}$，解得 $n = \frac{X - k^2}{2k - 1}$。

可以证明 $k$ 的范围为 $\pm O(\sqrt{X})$，直接枚举 $k$ 得到可能的 $n$，去重排序后输出。

时间复杂度：$O(\sqrt{|X|} + |V| \log |V|)$，其中 $|V|$ 为 解集 $|V|$ 的大小。

额外空间复杂度：$O(|V|)$，其中 $|V|$ 为 解集 $|V|$ 的大小。

### 参考代码

```cpp
#include <bits/stdc++.h>

using namespace std;

const int K = 15000000;

long long x;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> x;
	vector<long long> v;
	for (int i = -K; i <= K; i++)
		if ((x - 1LL * i * i) % (i * 2 - 1) == 0)
			v.push_back((x - 1LL * i * i) / (i * 2 - 1));
	sort(begin(v), end(v));
	v.erase(unique(begin(v), end(v)), end(v));
	cout << v.size() << '\n';
	for (size_t i = 0; i < v.size(); i++)
		cout << v[i] << "\n "[i + 1 < v.size()];
	return 0;
}
```

整场比赛题解：[AtCoder Beginner Contest 420 题解 (A~E & G)](https://www.luogu.com.cn/article/mtk8gdaa)。

---

### 题解 9：题解：AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：Debug618（UID 558147）
- 发布时间：2025-08-25 16:27
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/2b1x9eyw

## 思路

考虑把已知量放到等式一边，这样通常比较好计算。

根据 $X \le 10^{14}$，我们猜测可能是根号复杂度，于是考虑凑出两个东西相乘的形式。

于是
$$
\begin{aligned}
\sqrt{n^2+n+x}&=k\\
n^2+n+x&=k^2\\
x&=k^2-n^2-n\\
4x&=4k^2-4n^2-4n\\
4x-1&=4k^2-(4n^2+4n+1)\\
4x-1&=4k^2-(2n+1)^2\\
\end{aligned}
$$
令 $m = 2n + 1$，则
$$
\begin{aligned}
4x-1&=4k^2-m^2\\
4x-1&=(2k-m)(2k+m)\\
\end{aligned}
$$
~~还真凑出来了~~

故可以直接枚举 $4x - 1$ 的因子（即 $2k - m$ 和 $2k + m$），然后通过 $\dfrac{(2k + m) - (2k - m)}2 = m$ 算出 $m$ 的值。因为 $m = 2n + 1$，而 $n$ 是整数，所以 $m$ 肯定是一个奇数。然后再通过 $n = \dfrac{m - 1}2$ 算出 $n$，所有的 $n$ 就是答案。

注意枚举因子只能枚举到 $\sqrt{4x - 1}$，否则会 TLE。由于 $2k + m$ 和 $2k - m$ 是一对因子，所以实际上如果继续往后枚举，结果实际上只是把这两个因子调换顺序。这时我们算出来结果是 $-m$，故 $\dfrac{m - 1}2$ 和 $\dfrac{-m - 1}2$ 都是答案。

~~再注意一下~~，当 $4x - 1$ 是完全平方数时会得到两次相同的结果（都是 $0$），所以可以使用 `std::set` 来记录答案。

## Code
```cpp
#include <bits/stdc++.h>
using namespace std; 

int main () {
	
	// freopen("std.in", "r", stdin); 
	// freopen("std.out", "w", stdout); 
	
	ios::sync_with_stdio(0); 
	cin.tie(0); 
	
	long long x; 
	cin >> x; 
	x = (x << 2) - 1; 
	set<long long> ans; 
	for (long long i = 1; i * i <= abs(x); i++) {
		if (!(x % i)) {
			long long m = i - x / i >> 1; 
			if (m & 1) {
				ans.emplace(m - 1 >> 1); 
				ans.emplace(-m - 1 >> 1); 
			}
		}
	}
	cout << ans.size() << "\n"; 
	for (long long i : ans) cout << i << " "; 
	return 0; 
}

```

---

### 题解 10：题解：AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：include13_fAKe（UID 490484）
- 发布时间：2025-08-25 15:37
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/h78f3kdu

q1uple 随手切了，膜拜。

---

推式子：

$$m=\sqrt{n^2+n+x}$$

去根号：

$$m^2=n^2+n+x$$

$$(2m)^2=(2n)^2+4n+4x$$

$$(2m)^2=(2n+1)^2+4x-1$$

$$(2m)^2-(2n+1)^2=4x-1$$

把左边写成 $(a+b)(a-b)$ 的形式：

$$(2m+2n+1)(2m-2n-1)=4x-1$$

考虑把 $4x-1$ 拆成 $a\times b$，使得存在非负整数 $m$、整数 $n$ 满足：

$$\left\{\begin{matrix}
2m+2n+1=a \\
2m-2n-1=b
\end{matrix}\right.$$

枚举 $a,b$ 仅需 $\sqrt X$ 的时间复杂度。注意判重。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

inline int read(){
	int a=0,b=1;
	char c=getchar();
	while(!isdigit(c)){
		if(c=='-')	b=-1;
		c=getchar();
	}
	while(isdigit(c)){
		a=(a<<1)+(a<<3)+(c-'0');
		c=getchar();
	}
	return a*b;
}
inline void write(int x){
	if(x<0)	putchar('-'),x=-x;
	if(x>=10)	write(x/10);
	putchar(x%10+48); 
}
inline void write1(int x){
	write(x),putchar(' ');
}
inline void write2(int x){
	write(x),putchar('\n');
} 
vector<int> include13;
signed main(){
	int n=read()*4-1;
	for(int i=-2e7;i<=2e7;i++){
		if(i==0)	continue;
		int a=i,b=n/i;
		if(a*b==n){
			if((a-b-2)%4==0){
				include13.push_back((a-b-2)/4);
			}
		}
	}
	sort(include13.begin(),include13.end());
	int include13_fAKe=0;
	for(int i=1;i<include13.size();i++){
		if(include13[i]!=include13[i-1])	include13_fAKe++;
	} 
	write2(include13_fAKe+1);
	write1(include13[0]);
	for(int i=1;i<include13.size();i++){
		if(include13[i]!=include13[i-1])	write1(include13[i]);
	}
	putchar('\n');
	return 0;
}//ABC420G 一定要挽回罗琪钧的遗憾啊，一定会挽回罗琪钧的遗憾的！ 
```

---

### 题解 11：sqrt(n²+n+X)题解

- 作者：wenzhenhao（UID 1481238）
- 发布时间：2025-08-25 14:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1jpvjhuc

[题目传送门](https://atcoder.jp/contests/abc420/tasks/abc420_g)

#### 题目大意

输入一个数 $X$ ，求出所有 $n$ 使得 $\sqrt{n^{2}+n+X}$ 为正整数。  

#### 解题思路

令 $k=\sqrt{n^{2}+n+X}$。  

则 $k^{2}=n^{2}+n+X$。  

将等式两边同时乘以 $4$ ，得 $4n^{2}+4n+1+4X-1=4k^{2}$。  

接着配方，得 $(2n+1)^{2}+(4X-1)=(2k)^2$。  

即 $(2k)^2-(2n-1)^{2}=4X-1$。  

通过平方差公式，得 $(2k-2n-1)\times(2k+2n+1)=4X-1$。  

令 $a=2k-2n-1\;\;b=2k+2n+1$：    

$\frac{1}{4}(a+b)=\frac{1}{4}(4k)=k$。     

$\frac{1}{4}(\pm(b-a)-2)\begin{cases}\frac{1}{4}(b-a-2)=\frac{1}{4}(4n)=n_{1}\\\frac{1}{4}(a-b-2)=\frac{1}{4}(4n)=n_{2}\end{cases}$    

$a$ 的值可通过遍历获得， $b=\frac{C}{a}\;\;\;C=4X-1$。  

---

#### 解题代码

由于$a\times b=C$，所以只需要遍历`for(int a=1;a<=C_sqrt;i++)`，其中 `C_sqrt` $=\sqrt{C}$ 。  

考虑 $a,b$ 的正负性，我们`insert(a,b)`和`insert(-b,-a)` 其中  $a\le b$。  

实例代码使用`set`处理重复数字：

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
set<ll>solutions;
void func(ll a,ll b) 
{
	if(a>b)
		swap(a,b);
	if((a+b)%4==0) 
	{
		ll n1=(b-a-2)/4;
		ll n2=(a-b-2)/4;
		solutions.insert(n1);
		solutions.insert(n2);
	}
}
int main() 
{
	ll X;
	cin>>X;
	ll C=4*X-1;
	if(C==0)
		return 0;
	ll sqrt_C=sqrt(abs(C));
	for(ll i=1;i<=sqrt_C;i++) 
	{
		if(C%i==0) 
		{
			ll b=C/i;
			func(i,b);
			func(-b,-i);
		}
	}
	cout<<solutions.size()<<endl;
	for(ll q:solutions)
		cout<<q<<" ";
	return 0;
}
```
该程序时间复杂度约为 $O(\sqrt{4X-1})$。  
完结撒花!

---

### 题解 12：题解：AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：CommandSR（UID 844860）
- 发布时间：2025-08-25 16:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nh8nggm0

## 题意

给定一个整数 $X$。

找到所有整数 $n$ 使 $\displaystyle \sqrt{n^2+n+X}$ 是一个整数。

## 题解

考虑反过来考虑给定 $n$，什么情况下 $X$ 满足条件，考虑配方，对于前 $16$ 项有：

$X=-n$，$X=n+1$，$X=-3n+1$，$X=3n+4$，$X=-5n+4$，$X=5n+9$，$X=-7n+9$，$X=7n+16$。

原理很简单，首先要把一次项凑成一个偶数，也就是要配一个奇数，又因为 $n^2+n$ 不含常数项，所以常数项一定要是完全平方数。

所以反过来求 $n$，就有：

$n=-X$，$n=X-1$，$n=\frac{X-1}{-3}$，$n=\frac{X-4}{3}$，$n=\frac{X-4}{-5}$，$n=\frac{X-9}{5}$，$n=\frac{X-9}{-7}$，$n=\frac{X-16}{7}$。

然后枚举常数项的平方根两两分组计算就做完了。

## Code

```cpp
// ----------------- Main Code -----------------
int vec[20000005], po;
signed main() {
	int x = rd();
	F(k, 0, 1e7) {
		int cur = k * k;
		int nxt = (k+1) * (k+1);
		int n1 = (cur-x) / (2*k+1);
		int n2 = (x-nxt) / (2*k+1);
		if ((cur-x) % (-2*k-1) == 0) vec[++po] = n1;
		if ((x-nxt) % (2*k+1) == 0) vec[++po] = n2;
	}
	sort(vec + 1, vec + po + 1);
	po = unique(vec + 1, vec + po + 1) - vec - 1;
	cout << po << '\n';
	F(i, 1, po) cout << vec[i] << ' ';
	return 0;
}
```

---

### 题解 13：题解：AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：NyaingCBC（UID 581015）
- 发布时间：2025-08-25 15:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/a7iq96u3

## 思路分析

神秘比赛，G 题比 F 题简单得多。

设 $k=\sqrt{n^2+n+x}$，其中 $k$ 是一个整数。那么 $n^2+n+x=k^2$，整理得 $n^2+n+x-k^2=0$。

我们可以将其视为一个二次方程，判别式为 $\Delta = 1-4(x-k^2)=1-4x+4k^2$。

为了使 $n$ 为整数，判别式 $\Delta$ 必须是一个完全平方数，且 $n$ 必须是整数。

因此，我们需要 $1-4x+4k^2=m^2$，其中 $m$ 是一个整数。整理得 $(2k-m)(2k+m)=4x-1$。

由于 $4x-1$ 是一个固定的整数，我们可以将 $4x-1$ 分解为两个因子的乘积，这两个因子的差为 $2m$，和为 $4k$。

设 $a=2k-m,b=2k+m$，则 $a\times b=4x-1,b-a=2m$，并且 $k=\frac{a+b}{4},m=\frac{b-a}{2}$。

由于 $k$ 和 $m$ 必须是整数，因此 $a+b$ 能被 4 整除，$b-a$ 能被 2 整除。

因此，我们可以枚举 $4x-1$ 的所有因子对 $(a,b)$，使得 $a\times b=4x-1$，并且 $a+b$ 能被 4 整除。

对于每个这样的因子对，我们可以计算 $m=\frac{b - a}{2}$，然后，我们可以求解 $n=\frac{-1\pm m}{2}$。

由于 $n$ 必须是整数，因此 $-1 \pm m$ 必须是偶数，即 $m$ 必须是奇数。因此，我们需要 $m$ 是奇数。

算法流程：
1. 计算 $D = 4x - 1$。
2. 枚举所有包含负数的满足 $a\times b=D$ 的整数对 $(a,b)$。
3. 对于每个因子对 $(a,b)$：
   - 检查 $a+b$ 是否能被 4 整除。
   - 计算 $k=(a+b)/4,m=(b-a)/2$。
   - 检查 $m$ 是否为奇数。
   - 计算 $n=(-1\pm m)/2$ 并收集。
4. 去重排序后输出。

代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n, d, k, m, tn; vector<int>v;
signed main() {
	ios::sync_with_stdio(0);
	cin >> n; tn = abs(n = 4 * n - 1);
	for (int i = 1; i * i <= tn; ++i)
		if (tn % i == 0) {
			for (int k = 1; k <= 1; ++k) {
				int a = i, b = n / i;
				if ((a + b) % 4) break;
				int m = (b - a) / 2;
				if (m % 2 == 0) break;
				v.emplace_back((-1 + m) / 2);
				v.emplace_back((-1 - m) / 2);
			}
			for (int k = 1; k <= 1; ++k) {
				int a = -i, b = -n / i;
				if ((a + b) % 4) break;
				int m = (b - a) / 2;
				if (m % 2 == 0) break;
				v.emplace_back((-1 + m) / 2);
				v.emplace_back((-1 - m) / 2);
			}
		}
	sort(v.begin(), v.end());
	v.erase(unique(v.begin(), v.end()), v.end());
	cout << v.size() << endl;
	for (int i : v) cout << i << ' ';
}
```

---

### 题解 14：[ABC420G] sqrt(n²+n+X) 题解

- 作者：ToBeDetermined（UID 725640）
- 发布时间：2025-08-25 10:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/a4xf1z2t

$-10^{14} \le X \le 10^{14}$ 一眼根号复杂度。

这道题应该有很多做法。我的做法是尝试消掉 $n^2$，使得关于 $n$ 只出现了一次项。

$$
\begin{aligned}
&设\ \sqrt{n^2 + n + X} = n + k (k \in \mathbb{Z})\\
&\therefore n^2 + n + X = n^2 + 2nk + k^2\\
&\therefore n + X = 2nk + k^2\\
&\therefore X = k^2 + 2kn - n
\end{aligned}
$$

那么就可以枚举 $k$ 解出 $n$，当 $n$ 是整数是才是合法解。$k$ 是根号级别的，但是为了保险，$k$ 的值域可以开大一点。

[赛时提交记录](https://atcoder.jp/contests/abc420/submissions/68769089)，稍微卡了点常，所以写法有点沟槽。应该不卡常就用 set 去重也能过。

---

### 题解 15：题解：AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：biyi_mouse（UID 574849）
- 发布时间：2025-08-25 15:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/62m3h23j

MO。

$n^2 + n + X = Y^2$，配方有 $(n + \frac{1}{2})^2 + X - \frac{1}{4} = Y^2$，移项 $(2n + 1)^2 - 4Y^2 = 1 - 4X^2$。

平方差公式，$(2n + 1 - 2Y)(2n + 1 + 2Y) = 1 - 4X^2$，令 $A = 2n + 1 - 2Y, B = 2n + 1 + 2Y$，则 $n = \frac{A+B-2}{4}$。

注意到 $1 - 4X^2$ 为奇数，且 $A$ 与 $B$ 都是奇数。

因为 $n$ 是整数，所以 $A + B \equiv 2 \pmod 4$，又 $A, B \equiv 1 \pmod 4$ 或者 $A, B \equiv 3 \pmod 4$。

所以当且仅当 $A \equiv B \pmod 4$ 时合法，直接强行枚举一下 $1 - 4X^2$ 的因数然后判断即可。

$\Theta(\sqrt N)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define rep(i, a, b) for (int i = (a); i <= (b); i ++)
#define fro(i, a, b) for (int i = (a); i >= b; i --)
#define INF 0x3f3f3f3f
#define eps 1e-6
#define lowbit(x) (x & (-x))
#define reg register
#define IL inline
typedef long long LL;
typedef std::pair<int, int> PII;
inline int read() {
    int x = 0, f = 1;
    char ch = getchar();
    while (ch < '0' || ch > '9') { if (ch == '-') f = -1; ch = getchar(); }
    while (ch >= '0' && ch <= '9') { x = (x << 1) + (x << 3) + (ch ^ 48); ch = getchar(); }
    return x * f;
}

int x, y;
vector<int> ans;

signed main() {
    cin >> x;
    int D = 1 - 4 * x, t = abs(D);
    for (int i = 1; i <= t / i; i ++) {
        if (t % i == 0) {
            int A = i, B = t / i;
            if (D <= 0) {
                if ((-A % 4 + 4) % 4 == B % 4) ans.push_back((-A + B - 2) / 4); 
            } else {
                if (A % 4 == B % 4) ans.push_back((A + B - 2) / 4);
                if ((-A % 4 + 4) % 4 == (-B % 4 + 4) % 4) ans.push_back((-A - B - 2) / 4);
            }
            if (t / i != i) {
                A = t / i, B = i;
                if (D <= 0) {
                    if ((-A % 4 + 4) % 4 == B % 4) ans.push_back((-A + B - 2) / 4); 
                }
            }
        }
    }
    sort(ans.begin(), ans.end());
    cout << ans.size() << endl;
    for (auto x : ans) cout << x << ' ';
    return 0;
}
```

---

### 题解 16：题解：AT_abc420_g [ABC420G] sqrt(n²+n+X)

- 作者：Zhang_Shao_（UID 1269373）
- 发布时间：2025-08-25 14:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6lklw37k

### 题意
给定 $X \in \mathbb Z$，求出所有 $n \in \mathbb Z$ 满足 $\sqrt{n ^ 2 + n + X} \in \mathbb Z$。
### 思路
设 $k \in \mathbb Z$ 满足 $(n + k) ^ 2 = n ^ 2 + n + X$，则
$$\begin{aligned} (n + k) ^ 2 &= n ^ 2 + n + X \\ n ^ 2 + 2nk + k ^ 2 &=n ^ 2 + n + X \\ 2nk - n &= X - k ^ 2 \\ (2k - 1)n &= X - k ^ 2 \end{aligned}$$
即 $n = \frac{X - k ^ 2}{2k - 1}$。

作 $n = f(k)$ 图，当 $X > \frac{1}{4}$ 时，函数图像在 $(- \infty , \frac{1}{4})$ 与 $(\frac{1}{4} , \infty)$ 两段都单调递减，无限趋近于 $x = \frac{1}{2}$ 且分别交 $x$ 轴于 $(0 , - \sqrt{X})$ 和 $(0 , \sqrt{X})$；当 $X < \frac{1}{4}$ 时，函数图像两支无单调性，故求导，得 $f'(k) = \frac{- 2(k ^ 2 - k + X)}{(2k - 1) ^ 2}$。解 $f'(k) = 0$，得 $k = \frac{1 \pm \sqrt{1 - 4X}}{2}$。

假设 $n > 0$ 且 $\sqrt{n ^ 2 + n + X} \in \mathbb Z$，则
$$\begin{aligned} \sqrt{(- n - 1) ^ 2 + (- n - 1) + X} &= \sqrt{(n ^ 2 + 2n + 1) - n - 1 + X} \\ &= \sqrt{n ^ 2 + n + X} \in \mathbb Z \end{aligned}$$。

于是，当 $X > \frac{1}{4}$ 时，只需遍历 $k \in (\frac{1}{2} , \sqrt{X})$ 就能找出所有正数答案，进而反推非正数答案；当 $X < \frac{1}{4}$ 时，只需遍历 $k \in (\frac{1 - \sqrt{1 - 4X}}{2} , \frac{1}{2})$ 就能找出所有正数答案进而反推非正数答案。

故时间复杂度为 $\begin{cases} \sqrt{X} , X > \frac{1}{4} \\ \frac{1 - \sqrt{1 - 4X}}{2} , X < \frac{1}{4} \end{cases} \approx 10 ^ 7$
### 代码实现
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
signed main(){
    ios::sync_with_stdio(0);
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    int x;
    cin>>x;
	int cnt=0;
	stack<int> s;
	queue<int> q;
    if(x<=0){
		double w=x;
		double t=sqrt(1-4*w);
		double a=(1-t)/2;
		for(int i=0;i>=ceil(a);i--){
			if((x-i*i)%((i<<1)-1)==0){
				cnt++;
				q.push((x-i*i)/((i<<1)-1));
			}
		}
		cout<<(cnt<<1)<<"\n";
		while(q.size()){
			cout<<-q.front()-1<<" ";
			s.push(q.front());
			q.pop();
		}
		while(s.size()){
			cout<<s.top()<<" ";
			s.pop();
		}
		cout<<"\n";
	}else{
	    for(int i=1;i<=ceil(sqrt(double(x)));i++){
			if((x-i*i)%((i<<1)-1)==0){
				cnt++;
				q.push((x-i*i)/((i<<1)-1));
			}
		}
		cout<<(cnt<<1)<<"\n";
		while(q.size()){
			cout<<-q.front()-1<<" ";
			s.push(q.front());
			q.pop();
		}
		while(s.size()){
			cout<<s.top()<<" ";
			s.pop();
		}
		cout<<"\n";
	}
	return 0;
}
```

---

