# AT_m_solutions2019_c Best-of-(2n-1)

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_m_solutions2019_c

## 题目描述

高桥和青木将要玩一个游戏。他们会反复游戏直到其中一人胜利 $N$ 次。

他们玩游戏时，高桥、青木的胜率分别为 $A\%$、$B\%$，平局（双方均不获胜）的概率为 $C\%$。请计算游戏进行次数的估计值，并按以下方式输出。

我们可以找出两个互质的整数 $P$，$Q$，用 $P/Q$ 表示估计值。输出满足 $0 \leq R \leq 10^9+6$ 的整数 $R$，使得 $R \times Q \equiv P \pmod {10^9+7}$ 成立（在本题的条件下，整数 $R$ 总是唯一存在）。

## 输入格式

四个整数，分别为 $N$，$A$，$B$ 和 $C$。

## 输出格式

按照问题中的方法输出游戏次数的估计值。

## 样例

### 样例输入 #1

```text
1 25 25 50
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
4 50 50 0
```

### 样例输出 #2

```text
312500008
```

### 样例输入 #3

```text
1 100 0 0
```

### 样例输出 #3

```text
1
```

### 样例输入 #4

```text
100000 31 41 28
```

### 样例输出 #4

```text
104136146
```

## 提示

- $1 \leq N \leq 100000$
- $0 \leq A,B,C \leq 100$
- $A+B \geq 1$
- $A+B+C=100$
- 输入的数均是整数。

**【样例解释】**

【样例 1】因为 $N=1$，所以他们会重复游戏，直至一人胜利。因此，游戏次数的估计值为 $2$。

【样例 2】$C$ 可能是 $0$。

【样例 3】$B$ 也可能是 $0$。

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_m_solutions2019_c Best-of-(2n-1)

- 作者：include13_fAKe（UID 490484）
- 发布时间：2026-03-20 11:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/axfmh23y

AtCoder 选做时做到的题目。

以下均仅计算 Takahashi 获胜的情况，因为如果会了 Takahashi 获胜的情况，Aoki 获胜的情况是简单的。

首先考虑**没有平局**的情况：假如在 Takahashi 获胜时 Aoki 赢了 $i$ 次（$0\le i<n$），则需要在前 $n+i-1$ 次中选 $i$ 次取胜。（因为最后一次一定是 Takahashi 赢）

所以概率一定是这个式子：

$$\binom{n+i-1}{i}\times (\frac{a}{a+b})^n\times(\frac{b}{a+b})^i$$

然后考虑加入平局的情况。现在需要计算一个式子，就是抽到一次非平局的期望次数。

令 $e$ 为抽到平局的概率。

次数 $>0$ 的概率：$1$

次数 $>1$ 的概率：$e$

次数 $>2$ 的概率：$e^2$

次数 $>3$ 的概率：$e^3$

……

次数 $>x$ 的概率：$e^x$

计算期望就考虑给他们求和，即 $1+e+e^2+e^3+\dots$。

根据小学奥数，考虑将原数列 $1+e+e^2+e^3+\dots$ 与 $e+e^2+e^3+\dots$ 作差，得到的是答案的 $1-e$ 倍，其值为 $1$。所以实际的期望值为 $\dfrac{1}{1-e}$。

于是总贡献为：

$$(n+i)\times\frac{1}{1-e}\times\binom{n+i-1}{i}\times (\frac{a}{a+b})^n\times(\frac{b}{a+b})^i$$

时间复杂度 $O(n)$ 或 $O(n\log n)$。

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
const int mod=1e9+7;
const int N=5*114514;
inline int qpow(int x,int y){
	if(y==0)	return 1;
	if(y==1)	return x;
	int ret=qpow(x,y/2);
	ret=ret*ret%mod;
	if(y&1)	ret=ret*x%mod;
	return ret; 
}
inline int inv(int x){
	return qpow(x,mod-2);
}
int n,a,b,c;
int jc[N],inve[N];
inline void init(){
	jc[0]=inve[0]=1;
	for(int i=1;i<=500000;i++){
		jc[i]=jc[i-1]*i%mod;
	}
	inve[500000]=inv(jc[500000]);
	for(int i=500000;i>=1;i--){
		inve[i-1]=inve[i]*i%mod;
	}
}
int C(int x,int y){
	if(y<0||x<0||y>x)	return 0;
	return jc[x]*inve[y]%mod*inve[x-y]%mod;
}
int include13=0;
#undef int
int main(){
	#define int long long
//	cout<<inv(499122177)<<endl;
	init(),n=read(),a=read()*inv(100)%mod,b=read()*inv(100)%mod,c=read()*inv(100)%mod;
	for(int i=0;i<=n-1;i++){
		//某个地方要搞些 (1+x+x2+x3+...+x^infty)？其实就是 1/(1-x) 
//		include13+=(n+i)*inv((1-c+mod)%mod)%mod*qpow(a*inv(a+b)%mod,i)%mod*qpow(b*inv(a+b)%mod,n)%mod;
//		include13%=mod;
//		cout<<'#'<<i<<' '<<include13<<endl; 
//		include13+=(n+i)*inv((1-c+mod)%mod)%mod*qpow(a*inv(a+b)%mod,n)%mod*qpow(b*inv(a+b)%mod,i)%mod; 
//		include13%=mod;
//		cout<<'#'<<i<<' '<<include13<<endl;
//		
//		include13+=inv((1-c+mod)%mod);
		include13+=(n+i)*inv((1-c+mod)%mod)%mod*C(n+i-1,i)%mod*qpow(a*inv(a+b)%mod,i)%mod*qpow(b*inv(a+b)%mod,n)%mod;
		include13+=(n+i)*inv((1-c+mod)%mod)%mod*C(n+i-1,i)%mod*qpow(a*inv(a+b)%mod,n)%mod*qpow(b*inv(a+b)%mod,i)%mod;
		include13%=mod;
	}
	write(include13);
	return 0;
}//重振绵中荣光我辈义不容辞，重振四川荣光我辈义不容辞！ 
```

---

### 题解 2：AT_m_solutions2019_c

- 作者：COsm0s（UID 526017）
- 发布时间：2024-02-02 19:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/78aoojn4

我们令 A 赢得了这场比赛（获胜 $n$ 轮）。

那么 B 有 $0\sim n - 1$ 共 $n$ 个赢的可能。

我们确定 A 与 B 的相对取胜位置，类似以下情况（设 $A$ 代表 A 赢，$B$ 代表 B 赢，$\cdots$ 即平局）：

`A...B...AA...B...B...AAA...A`

对于这个相对取胜位置，我们可以知道，对于 B 获胜 $i$ 局，总共有 $n+i$ 个非平局。

但是显然第 $n+i$ 局只能由 A 取胜。

所以我们总共有 $n+i$ 个“空位”可以插入平局。

设一段平局加一个非平局的期望为 $P$。

那么，

$$

P=\sum\limits_{i=0}^{\infty}(1-a-b)^i=\frac{1}{a+b}

$$

再返回来看没有平局的情况下的期望。

$n+i$ 个非平局中最后一个恒为 $A$，那么其方案数为 $\dbinom{n+i-1}{n-1}$。

那么其期望即为：

$$
	\sum\limits_{i=0}^n\dbinom{n+i-1}{n-1}\left(\dfrac{a}{a+b}\right)^n\left(\dfrac{b}{a+b}\right)^i
$$

那么答案即为：

$$
	S=\sum\limits_{i=0}^n\dbinom{n+i-1}{n-1}\left(\dfrac{a}{a+b}\right)^n\left(\dfrac{b}{a+b}\right)^i(n+i)\left(\frac{1}{a+b}\right)
$$

---

### 题解 3：题解 AT5011 Best-of-(2n-1)

- 作者：tzc_wk（UID 115194）
- 发布时间：2021-04-06 20:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/chhpmg9p

[Atcoder 题面传送门](https://atcoder.jp/contests/m-solutions2019/tasks/m_solutions2019_c) & [洛谷题面传送门](https://www.luogu.com.cn/problem/AT5011)

无穷级数求和的简单题，稍微写写吧，正好也算帮我回忆下组合数这一块的内容。

首先我们不妨假设 A 赢，B 赢的情况就直接镜像一下即可。我们枚举 B 在 A 赢之前赢了多少局，设为 $j$，由于题目规定只要有人赢的局数到达 $n$ 就停止，因此最后一场比赛必须是 A 赢，而前面相当于在 $n-1+j$ 个场次中选择 $n-1$ 场留给 A 赢，剩余留给 B 赢，方案数 $\dbinom{n-1+j}{n-1}$，而 A 赢 $n$ 场的概率为 $A^n$，B 赢 $j$ 场的概率为 $B^j$，因此这部分的概率为 $\dbinom{n-1+j}{n-1}\times A^n\times B^j$。

接下来考虑平局的问题，按照套路我们枚举有多少次平局，设为 $i$，显然 $i$ 场平局的概率为 $C^i$，而将 $i$ 场平局插入原本 $n-1+j$ 场分出胜负的比赛，根据隔板法可知方案数为 $\dbinom{n-1+j+i}{i}$，最后乘上个比赛次数 $i+j+n$ 就是期望，因此我们可以初步得到答案的表达式：

$$ans_A=\sum\limits_{j=0}^{n-1}\dbinom{n-1+j}{n-1}\times A^n\times B^j\sum\limits_{i=0}^{\infty}C^i\dbinom{n-1+j+i}{i}\times(n+j+i)$$

由于这是个无穷级数，无法直接求和，需将其转化为封闭形式后再计算。注意到后面的 $\sum\limits_{i=0}^{\infty}C^i\dbinom{n-1+j+i}{i}\times(n+j+i)$，如果不看那个 $\times(n+j+i)$，是非常容易转化为封闭形式的，根据生成函数的知识它就是 $\dfrac{1}{(1-C)^{n+j}}$，重点在于后面的 $\times(n+j+i)$ 怎样处理，一个想法是将 $n+j+i$ 拆成 $n+j$ 和 $i$，前面的 $\sum\limits_{i=0}^{\infty}C^i\dbinom{n-1+j+i}{i}\times(n+j)$ 相当好处理，直接乘个 $n+j$ 即可，但是 $\sum\limits_{i=0}^{\infty}C^i\dbinom{n-1+j+i}{i}\times i$ 比较棘手，我花费了九牛二虎之力找这东西的封闭形式，xtbz，果然 wtcl 了啊（

注意到 $(n+j+i)$ 与前面二项式系数的 $n-1+j+i$ 只差一个 $1$，因此很容易联想到吸收恒等式 $\dbinom{n}{k}\times k=\dbinom{n-1}{k-1}\times n$，但是如果直接化后面还是会多出个 $i$，~~等于啥都没干~~，不过显然 $\dbinom{n-1+j+i}{i}=\dbinom{n-1+j+i}{n+j-1}$，而 $\dbinom{n-1+j+i}{n+j-1}\times(n+j+i)=\dbinom{n+j+i}{n+j}\times(n+j)=\dbinom{n+j+i}{i}\times(n+j)$，故 $\sum\limits_{i=0}^{\infty}C^i\dbinom{n-1+j+i}{i}\times(n+j+i)=\sum\limits_{i=0}^{\infty}C^i\dbinom{n+j+i}{i}\times(n+j)$，噫，好，$i$ 没了，这下就可以直接套公式求和了，故：

$$ans_A=\sum\limits_{j=0}^{n-1}\dbinom{n-1+j}{n-1}\times A^n\times B^j\times\dfrac{1}{(1-C)^{n+j+1}}\times(n+j)$$

随便算一下即可，时间复杂度 $\mathcal O(n)/\mathcal O(n\log n)$，取决于你怎么实现。

~~最后，无限 orz ycx，他的方法比我不知道简便到哪里去了 ！！！11~~

```cpp
const int MAXN=2e5;
const int INV100=5.7e8+4;
const int MOD=1e9+7;
int qpow(int x,int e){
	int ret=1;
	for(;e;e>>=1,x=1ll*x*x%MOD) if(e&1) ret=1ll*ret*x%MOD;
	return ret;
}
int n,A,B,C,fac[MAXN*2+5],ifac[MAXN*2+5];
void init_fac(int n){
	fac[0]=ifac[0]=ifac[1]=1;
	for(int i=2;i<=n;i++) ifac[i]=1ll*ifac[MOD%i]*(MOD-MOD/i)%MOD;
	for(int i=1;i<=n;i++) fac[i]=1ll*fac[i-1]*i%MOD,ifac[i]=1ll*ifac[i-1]*ifac[i]%MOD;
}
int binom(int x,int y){return 1ll*fac[x]*ifac[y]%MOD*ifac[x-y]%MOD;}
int main(){
	scanf("%d%d%d%d",&n,&A,&B,&C);
	A=1ll*A*INV100%MOD;B=1ll*B*INV100%MOD;C=1ll*C*INV100%MOD;
	init_fac(n*2);C=qpow(MOD+1-C,MOD-2);int ans=0;
//	printf("%d %d %d\n",A,B,C);
	for(int i=0;i<n;i++){
		ans=(ans+1ll*binom(n-1+i,n-1)*qpow(A,n)%MOD*qpow(B,i)%MOD*qpow(C,n+i+1)%MOD*(n+i))%MOD;
		ans=(ans+1ll*binom(n-1+i,n-1)*qpow(B,n)%MOD*qpow(A,i)%MOD*qpow(C,n+i+1)%MOD*(n+i))%MOD;
	} printf("%d\n",ans);
	return 0;
}
```

---

### 题解 4：AT5011

- 作者：chenxia25（UID 138400）
- 发布时间：2021-04-04 14:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oce4dite

首先有这个平局这个东西存在，使得次数可能达到无限。我们不列无穷级数，想办法把这个平局给搞掉。我们可以重新定义「一次」为从当前开始第一次分出胜负，这样次数显然是有限的，就很好求。而这两者的转化恰好是成比例的，原定义下的答案显然是新定义下的答案乘以「新的一次在原定义下的期望次数」，而这显然是个定值。设它为 $e$，显然满足 $e=1+Ce$，所以 $e=\dfrac{1}{1-C}$（这个 $e$ 其实也能列无穷级数求）。

然后考虑新问题的答案。那次数显然少则 $n$，多则 $2n-1$，枚举一下，考虑每种的概率是多少。假设 A 赢了，最后一步显然一定要是 A，前面要有 $n-1$ 个 A 和 $i-n$ 个 B，总分布方式数是 $\dbinom{i-1}{n-1}$。而每种出现的概率为 $A^nB^{i-n}$。B 赢的话就镜像一波，容易列出 $i$ 次的概率。然后乘以 $ie$ 加起来就是答案的期望值啦。

代码就不用给了吧 qwq

---

### 题解 5：题解：AT_m_solutions2019_c Best-of-(2n-1)

- 作者：AC_love（UID 186472）
- 发布时间：2024-11-09 23:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gnwx587v

令 $a = A\%, b = B\%, c = C\%$。

先考虑 $c = 0$ 的情况。

此时每局游戏一定有一个人获胜，因此最少 $n$ 轮最多 $2n - 1$ 轮之后就能分出胜负。

我们直接枚举游戏进行的轮次数 $n + i$，其中 $i$ 是最后没赢到 $n$ 轮的人赢的轮数。

此时如果 $a$ 获胜，那么最后一个数一定是 $a$，前面 $n + i - 1$ 个数里有 $n - 1$ 个 $a$。

这个方案数应该是：

$${n + i - 1\choose n - 1}$$

期望步数等于：

$${n + i - 1\choose n - 1} \times  a^nb^i \times (n + i)$$

$b$ 获胜的情况同理，最后统计的答案应该是：

$$\sum_{i = 0}^{n - 1}{n + i - 1\choose n - 1} \times  (a^nb^i + a^ib^n) \times (n + i)$$

现在加入了平局，我们该怎么办呢？

我们考虑期望每 $k$ 轮就会出现一轮有人获胜的情况，那么拿刚才的答案乘上 $k$ 即可。

$k$ 怎么求？$1$ 轮游戏有 $1 - c$ 的期望出现有人获胜的情况，$k$ 轮游戏有 $1$ 的期望出现有人获胜的情况。有：

$$\dfrac{1}{1 - c} = \dfrac{k}{1}$$

即：

$$k = \dfrac{1}{1 - c}$$

需要注意刚才的 $a, b$ 应该改成形如 $\dfrac{a}{a + b}, \dfrac{b}{a + b}$ 的形式，因为这个时候 $c$ 已经不等于 $0$ 了。

[code](https://atcoder.jp/contests/m-solutions2019/submissions/59635892)

---

### 题解 6：AT_m_solutions2019_c 题解

- 作者：Zhao_daodao（UID 749636）
- 发布时间：2023-12-15 21:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/grkkx0ma

## solution

推了一会式子就推出来了。

### 对于 $O(n^2)$
考虑 `DP`。设 $dp_{i,j}$ 表示第一个人赢了 $i$ 次，第二个人赢了 $j$ 次的期望。

能推出状态转移方程：

$dp_{i,j}=\frac{a}{100}\times dp_{i-1,j}+\frac{b}{100}\times dp_{i,j-1}+\frac{c}{100}\times dp_{i,j}$

将式子移项并化简，得到了一条更简洁的式子：

$dp_{i,j}=\frac{a}{100-c}\times dp_{i-1,j}+\frac{b}{100-c}\times dp_{i,j-1}$
### 接下来

考虑 $dp_{0,0}$ 对 $dp_{n,i}$ 的贡献。

因为最后一次一定是 $A$ 赢，所以贡献是：

$dp_{0,0}\times \dbinom{n-1}{i-1}\times (\frac{a}{100-c})^{n}\times (\frac{b}{100-c})^{i}$

现在主要是难以求出 $dp_{0,0}$。

考虑极限，$dp_{0,0}$ 只能是很多个平局，通过样例一能够发现：

$dp_{0,0}=1+\frac{c}{100}+(\frac{c}{100})^{2}+(\frac{c}{100})^{3}+\cdots+(\frac{c}{100})^{\infty }$。

两边同时乘 $\frac{c}{100}$，得：

$\frac{c}{100}\times dp_{0,0}=\frac{c}{100}+(\frac{c}{100})^{2}+(\frac{c}{100})^{3}+\cdots+(\frac{c}{100})^{\infty }$

两式相减：

$\frac{100-c}{100}\times dp_{0,0}=1$

即：

$dp_{0,0}=\frac{100}{100-c}$

带回原式 $dp_{n,i}$ 就算出来了。

---

