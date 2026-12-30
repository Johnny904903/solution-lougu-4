# AT_abc471_g [ABC471G] Caeser Syllables

- 难度：省选/NOI−（difficulty=6）
- 标签：O2优化, 容斥原理, 分块, 快速数论变换 NTT, bitset
- 提供者：洛谷
- 时间限制：5000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc471_g

## 题目描述

有 $K$ 种符号，编号为 $0$ 到 $K-1$。

每个符号要么是元音，要么不是元音。当 $V_j = 1$ 时，符号 $j$ 是**元音**；当 $V_j = 0$ 时，符号 $j$ 不是元音。

一个符号串的**音节数**定义为该符号串中**仅由元音组成的极大连续子段**的数量。形式化地，对于长度为 $N$ 的符号串 $(a_1, \dots, a_N)$，其音节数为满足以下所有条件的整数对 $(l, r)$（$1 \le l \le r \le N$）的数量：

- 符号 $a_l, \dots, a_r$ 全部是元音；
- 若 $l > 1$，则符号 $a_{l-1}$ 不是元音；
- 若 $r < N$，则符号 $a_{r+1}$ 不是元音。

给定长度为 $N$ 的数列 $A = (A_1, \dots, A_N)$。对于每个 $k = 0, \dots, K-1$，回答以下问题：

- 定义长度为 $N$ 的符号串 $A' = (A'_1, \dots, A'_N)$，其中 $A'_i := (A_i + k) \bmod K$。求 $A'$ 的音节数。

## 输入格式

输入第一行包含六个整数 $N, K, \mathrm{seed}, M$。

接下来一行包含 $M$ 个整数 $b_1, b_2, \dots, b_M$。

接下来一行包含 $K$ 个整数 $V_0, V_1, \dots, V_{K-1}$。

本题使用一种特殊的输入方式。题目不直接给出 $A_1, \dots, A_N$，而是给出 $\mathrm{seed}, M, b_1, \dots, b_M$。请按照以下伪代码恢复 $A_1, \dots, A_N$：
$$
\def\arraystretch{1.2}
    \begin{array}{ll}
    \hline
    & \mathrm{state} \leftarrow \mathrm{seed} \\
    &\textbf{for }i = 1, \dots, N: \\
    &\qquad\textbf{if}\ \ i \leq M :\\
    &\qquad \qquad\qquad A_i \leftarrow b_i\\
    &\qquad\textbf{else}: \\ 
    & \qquad\qquad x \leftarrow \left( ((\mathrm{state} \gg 18) \oplus \mathrm{state}) \gg 27 \right) \bmod 2^{32} \\
    &\qquad\qquad r \leftarrow \mathrm{state} \gg 59     \\
    &\qquad\qquad y \leftarrow \left( (x \gg r) + (x \ll (32-r)) \right) \bmod 2^{32} \\
    &\qquad\qquad A_i \leftarrow y \bmod K \\
    &\qquad\qquad \mathrm{state} \leftarrow (\mathrm{state} \times 6364136223846793005 + 2026081520260815) \bmod 2^{64}\\
    \hline
    \end{array} 
    $$

    


其中：
- $\oplus$ 表示按位异或（XOR）；
- $\gg$ 表示右移位运算（$\lfloor s / 2^t \rfloor$）；
- $\ll$ 表示左移位运算（$s \times 2^t$）；
- 所有变量均为无符号 64 位整数。

## 输出格式

输出 $K$ 行。第 $m$ 行（$1 \le m \le K$）输出 $k = m-1$ 时的答案。

## 样例

### 样例输入 #1

```text
4 6 12233445577788999 4
4 2 4 1
1 1 0 0 1 0
```

### 样例输出 #1

```text
2
0
1
2
1
2
```

### 样例输入 #2

```text
15 12 998154573227378904 2
5 6
0 0 1 1 0 1 0 0 1 1 0 1
```

### 样例输出 #2

```text
4
4
3
3
3
4
4
4
3
3
3
4
```

### 样例输入 #3

```text
7000000 15 409873722375451899 3
7 0 4
1 0 1 1 1 0 1 1 1 0 1 0 1 0 0
```

### 样例输出 #3

```text
1680078
1681239
1679837
1680730
1680470
1679454
1679615
1679371
1681263
1679670
1680218
1680010
1680211
1680521
1681744
```

## 提示

**【样例 1 解释】**

该样例中 $A = (4, 2, 4, 1)$。

- $k = 0$ 时，$A' = (4, 2, 4, 1)$，音节数为 $2$；
- $k = 1$ 时，$A' = (5, 3, 5, 2)$，音节数为 $0$；
- $k = 2$ 时，$A' = (0, 4, 0, 3)$，音节数为 $1$；
- $k = 3$ 时，$A' = (1, 5, 1, 4)$，音节数为 $2$；
- $k = 4$ 时，$A' = (2, 0, 2, 5)$，音节数为 $1$；
- $k = 5$ 时，$A' = (3, 1, 3, 0)$，音节数为 $2$。

**【样例 2 解释】**

该样例中 $A = (5, 6, 0, 6, 8, 8, 8, 3, 0, 2, 3, 7, 3, 2, 5)$。

**【数据范围】**

- $1 \le N \le 7 \times 10^6$；
- $1 \le K \le 2300$；
- $0 \le A_i \le K-1$（$1 \le i \le N$）；
- $V_j \in \{0, 1\}$（$0 \le j \le K-1$）；
- $0 \le \mathrm{seed} \le 2^{60} - 1$；
- $1 \le M \le \min(N, 10^5)$；
- $0 \le b_i \le K-1$（$1 \le i \le M$）；
- 所有输入值均为整数。

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_abc471_g [ABC471G] Caeser Syllables

- 作者：__yhz（UID 781428）
- 发布时间：2026-08-16 09:09
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/px8m55nn

似乎与官方做法不同。

观察数据范围，可以发现 $NK≈1.61\times10^{10},K^3≈1.22\times10^{10}$，都多了大约 $100$ 倍，这启示我们可以用 bitset 的常数把它抵消掉。

考虑对每个音符保存一个 bitset $b_c$ 表示它的每种位移是否为元音。然后对于相邻的字符 $x,y$，$b_y\oplus(b_x\land b_y)$ 则表示 $y$ 是哪些位移中的一个段的开头。对于 $a_1$，所有 $b_{a_1}$ 都是一个段的开头。

现在问题变成了：给定 $N$ 个长为 $K$ 的 bitset，统计每一**位**的 1 的出现个数。要求 $O(NK/\omega)$。

~~可以考虑将这个 $N\times K$ 的位矩阵转置，但我不会~~。所以这有一种复杂度平衡的方法：考虑 $B$ 位分一段，对于每一段开一个 $2^B$ 的数组 $cnt$，表示在这一段上每种情况的出现次数。最后将每个段上的 $cnt_{i,S}$ 还原到 $ans_{(i-1)B}\sim ans_{iB-1}$。

复杂度 $O\left(\dfrac KB(N+2^B)\right)$，取 $B=16$ 可以通过，需要手写 bitset。

本以为要卡常，结果赛时直接 4s 过了

```cpp
ll n,m,rr,ans[2405];
int a[7000005],w[150][65539];
ull sd;
struct bs{ull a[37];bs(){memset(a,0,sizeof a);}}b[2305];
bs get(bs a,bs b){bs c;F(i,0,35)c.a[i]=a.a[i]^(a.a[i]&b.a[i]);return c;}
void ins(bs f){F(i,0,143)w[i][(f.a[i/4]>>(i%4*16))&65535]++;}
int main(){
	n=rd(),m=rd(),sd=rd(),rr=rd();
	F(i,1,rr)a[i]=rd();
	F(i,rr+1,n){
		ull x=(ui)(((sd>>18)^sd)>>27),r=sd>>59;
		a[i]=((ui)((x>>r)+(x<<32-r)))%m;
		sd=sd*6364136223846793005ull+2026081520260815ull;
	}
	F(i,0,m-1)if(rd())F(j,0,m-1){
		ll x=(i-j+m)%m;
		b[j].a[x>>6]|=1ull<<(x&63);
	}
	ins(b[a[1]]);
	F(i,2,n)ins(get(b[a[i]],b[a[i-1]]));
	F(i,0,145)for(ll j=65535;j;j--)
		ans[i*16+__lg(j&-j)]+=w[i][j],w[i][j-(j&-j)]+=w[i][j];
	F(i,0,m-1)cout<<ans[i]<<"\n";
	return 0;
}
```

---

### 题解 2：题解：AT_abc471_g [ABC471G] Caeser Syllables

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-08-16 11:19
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/quygq6v5

绿题做法。

跑得很快，400 毫秒过掉。

经典结论，答案等于 $1$ 的个数减去相邻为 $1$ 的个数。

我们定义 $M(i,k)$ 表示第 $i$ 个数在 $k$ 偏移时是否为元音。

发现这是难以 `std::bitset` 做的。但是 $M^{\mathrm T}$ 时可以直接左移再与一下 $O(NK/w)$ 做。

现在需要快速转置 $0/1$ 矩阵。

我们考虑将矩阵拆分成 $w\times w$ 的小矩阵然后依次转置。

然后就有一种神秘矩阵转置方法。（现学这一块）



先转置 $(i,i+1)$ 然后转置 $(i,i+2)$，$(i,i+4)$，$(i,i+8)$，一直到 $(i,i+32)$。


这样好像是 $O(w\log w)$ 的。不过常数非常小！


```cpp
void trans64(ull in[64],ull out[64]){//转置64*64矩阵
    // ull x[64];//转出来：偏移k在i=s*64+j时是否为元音
    memcpy(x,in,64*sizeof(ull));
    for(int i=0;i<64;i+=2){
        ull a=x[i],b=x[i+1];
        x[i]=(a&0x5555555555555555ull)|((b&0x5555555555555555ull)<<1);
        x[i+1]=((a&0xaaaaaaaaaaaaaaaaull)>>1)|(b&0xaaaaaaaaaaaaaaaaull);
    }
    for(int i=0;i<64;i+=4){
        ull a1=x[i],a2=x[i+1],a3=x[i+2],a4=x[i+3];
        x[i]=(a1&0x3333333333333333ull)|((a3&0x3333333333333333ull)<<2);
        x[i+2]=((a1&0xccccccccccccccccull)>>2)|(a3&0xccccccccccccccccull);
        x[i+1]=(a2&0x3333333333333333ull)|((a4&0x3333333333333333ull)<<2);
        x[i+3]=((a2&0xccccccccccccccccull)>>2)|(a4&0xccccccccccccccccull);
    }
    for(int i=0;i<64;i+=8){
        for(int j=0;j<4;j++){
            int p1=i+j,p2=i+j+4;
            ull a=x[p1],b=x[p2];
            x[p1]=(a&0x0f0f0f0f0f0f0f0full)|((b&0x0f0f0f0f0f0f0f0full)<<4);
            x[p2]=((a&0xf0f0f0f0f0f0f0f0ull)>>4)|(b&0xf0f0f0f0f0f0f0f0ull);
        }
    }
    for(int i=0;i<64;i+=16){
        for(int j=0;j<8;j++){
            int p1=i+j,p2=i+j+8;
            ull a=x[p1],b=x[p2];
            x[p1]=(a&0x00ff00ff00ff00ffull)|((b&0x00ff00ff00ff00ffull)<<8);
            x[p2]=((a&0xff00ff00ff00ff00ull)>>8)|(b&0xff00ff00ff00ff00ull);
        }
    }
    for(int i=0;i<64;i+=32){
        for(int j=0;j<16;j++){
            int p1=i+j,p2=i+j+16;
            ull a=x[p1],b=x[p2];
            x[p1]=(a&0x0000ffff0000ffffull)|((b&0x0000ffff0000ffffull)<<16);
            x[p2]=((a&0xffff0000ffff0000ull)>>16)|(b&0xffff0000ffff0000ull);
        }
    }
    for(int j=0;j<32;j++){
        int p1=j,p2=j+32;
        ull a=x[p1],b=x[p2];
        x[p1]=(a&0x00000000ffffffffull)|((b&0x00000000ffffffffull)<<32);
        x[p2]=((a&0xffffffff00000000ull)>>32)|(b&0xffffffff00000000ull);
    }
    for(int i=0;i<64;i++)out[i]=x[i];
}
```
:::success[这什么神人十六进制数]
放到计算器里看看就懂了。
:::


好了，剩下的部分我们直接用 $\operatorname{popcount}(x)-\operatorname{popcount}(x\operatorname{and}x/2)$ 即可。不过还要统计一下块间贡献，因此需要记一下上一块的最后一位。

其实实现过程中已经做了 bitset 的任务。本质上是手写了一个。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ull unsigned long long
const int maxm=1e5+10,maxn=7e6,maxk=2310,w=64;
int B[maxm],A[maxn];//上一个块的最后一个
ull pat[maxk][maxk/w+5],tot[maxk],n1[maxk],lab[maxk],x[w],tmp[w],in[w],out[w];//pat[i][s][j]:符号i在k=s*64+j时是否为元音
bool v[maxn];
#define L(i) ((i)<<6) //i*64
#define R(i) (((i)<<6)|((1<<6)-1)) //i*64+63
void trans64(ull in[64],ull out[64]){//转置64*64矩阵
    // ull x[64];//转出来：偏移k在i=s*64+j时是否为元音
    memcpy(x,in,64*sizeof(ull));
    for(int i=0;i<64;i+=2){
        ull a=x[i],b=x[i+1];
        x[i]=(a&0x5555555555555555ull)|((b&0x5555555555555555ull)<<1);
        x[i+1]=((a&0xaaaaaaaaaaaaaaaaull)>>1)|(b&0xaaaaaaaaaaaaaaaaull);
    }
    for(int i=0;i<64;i+=4){
        ull a1=x[i],a2=x[i+1],a3=x[i+2],a4=x[i+3];
        x[i]=(a1&0x3333333333333333ull)|((a3&0x3333333333333333ull)<<2);
        x[i+2]=((a1&0xccccccccccccccccull)>>2)|(a3&0xccccccccccccccccull);
        x[i+1]=(a2&0x3333333333333333ull)|((a4&0x3333333333333333ull)<<2);
        x[i+3]=((a2&0xccccccccccccccccull)>>2)|(a4&0xccccccccccccccccull);
    }
    for(int i=0;i<64;i+=8){
        for(int j=0;j<4;j++){
            int p1=i+j,p2=i+j+4;
            ull a=x[p1],b=x[p2];
            x[p1]=(a&0x0f0f0f0f0f0f0f0full)|((b&0x0f0f0f0f0f0f0f0full)<<4);
            x[p2]=((a&0xf0f0f0f0f0f0f0f0ull)>>4)|(b&0xf0f0f0f0f0f0f0f0ull);
        }
    }
    for(int i=0;i<64;i+=16){
        for(int j=0;j<8;j++){
            int p1=i+j,p2=i+j+8;
            ull a=x[p1],b=x[p2];
            x[p1]=(a&0x00ff00ff00ff00ffull)|((b&0x00ff00ff00ff00ffull)<<8);
            x[p2]=((a&0xff00ff00ff00ff00ull)>>8)|(b&0xff00ff00ff00ff00ull);
        }
    }
    for(int i=0;i<64;i+=32){
        for(int j=0;j<16;j++){
            int p1=i+j,p2=i+j+16;
            ull a=x[p1],b=x[p2];
            x[p1]=(a&0x0000ffff0000ffffull)|((b&0x0000ffff0000ffffull)<<16);
            x[p2]=((a&0xffff0000ffff0000ull)>>16)|(b&0xffff0000ffff0000ull);
        }
    }
    for(int j=0;j<32;j++){
        int p1=j,p2=j+32;
        ull a=x[p1],b=x[p2];
        x[p1]=(a&0x00000000ffffffffull)|((b&0x00000000ffffffffull)<<32);
        x[p2]=((a&0xffffffff00000000ull)>>32)|(b&0xffffffff00000000ull);
    }
    for(int i=0;i<64;i++)out[i]=x[i];
}
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    int N,K;
    ull seed,m,state,x,r,y;
    cin>>N>>K>>seed>>m;
    state=seed;
    for(int i=0;i<m;i++)cin>>B[i];
    for(int i=0;i<N;i++){
        if(i<m){
            A[i]=B[i];
            continue;
        }
        x=(((state>>18)^state)>>27)%(1ull<<32);
        r=state>>59;
        y=((x>>r)+(x<<(32-r)))%(1ull<<32);
        A[i]=y%K;
        state=(state*6364136223846793005ll+2026081520260815ll);
    }
    int blon=(N+w-1)/w,blok=(K+w-1)/w;
    for(int i=0;i<K;i++)cin>>v[i];
    for(int i=0;i<K;i++){
        for(int j=0;j<blok;j++){
            int len=min(w,K-L(j));
            for(int z=0;z<len;z++){
                int k=L(j)+z;//偏移=k
                if(v[(i+k)%K])pat[i][j]|=(1ull<<z);
            }
        }
    }
    //MAT[i][k]:v[(a[i]+k)%K]
    for(int i=0;i<blon;i++){
        int len=min(w,N-L(i));
        if(!len)break;
        for(int j=0;j<len;j++)tmp[j]=A[L(i)+j];
        // for(int j=len;j<w;j++)tmp[j]=0;
        for(int j=0;j<blok;j++){
            int len2=min(w,K-L(j));
            if(!len2)break;
            for(int z=0;z<len;z++)in[z]=pat[tmp[z]][j]&((len2==w)?(~0ull):((1ull<<len2)-1));
            trans64(in,out);
            for(int z=0;z<len2;z++){
                ull zt=out[z]&((len==w)?(~0ull):((1ull<<len)-1));
                int k=L(j)+z;
                tot[k]+=__builtin_popcountll(zt);//总元音
                n1[k]+=__builtin_popcountll(zt&(zt>>1));//相邻元音
                if(lab[k]&&(zt&1ull))n1[k]++;//上一块最后一个和这一块第一个都是元音
                lab[k]=(zt>>(len-1))&1ull;
            }
        }
    }
    for(int i=0;i<K;i++){
        cout<<tot[i]-n1[i]<<endl;
    }
    return 0;
}
```

复杂度 $O(NK\log w/w)$。


:::info[声明]
快速转置那部分是通过 AI 查询得到。

AI 给出了文献。
:::

---

### 题解 3：题解：AT_abc471_g [ABC471G] Caeser Syllables

- 作者：Aux_sky（UID 1096250）
- 发布时间：2026-08-16 16:06
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/tbv6izns

NTT 力大砖飞。

首先我们考虑如何计算连续段数，其实简单思考一下就是对于每一个 $k$，算 $i$ 为 $1$，$i-1$ 为 $0$ 的位置数。

$Ans_k=\displaystyle\sum [V_{a_{i-1}+k}=0 \land V_{a_i+k}=1]$。

那么我们记一个桶 $H_{x,y}$ 表示 $a_{i-1}=x,a_i=x+y$ 的数量，再记 $G_{x,y}=[V_x=0\land V_{x+y}=1]$。

那么答案形如 $\displaystyle F_k=\sum_{i,j}H_{i,j}\times G_{i+k,j}$。

考虑枚举 $j$，即 $\displaystyle F_k=\sum_{i}H_i\times G_{i+k}$。

这是一个差卷积的形式，把 $H$ 翻转之后跑 NTT 就可以了。

特殊处理 $a_1$ 的贡献。

虽然说总方案数超过了 $998244353$，但是由于数据后面一大段都是随机生成的，所以不会超过 $998244353$。

复杂度 $\mathcal O(n+K^2\log K)$，常数极大。

::::success[Code]
```cpp
void solve(int p){
	int len=1;
	while(len<Q*3)len<<=1;
	for(int i=0;i<len;++i)G[i]=H[i]=0;
	for(int i=0;i<Q+Q;++i)
		G[i]=(!b[i%Q])&b[(i+p)%Q];
	for(int i=0;i<Q;++i)
		H[Q-i]=t[i][(i+p)%Q];
	NTT(H,len,1);
	NTT(G,len,1);
	for(int i=0;i<len;++i)F[i]=H[i]*G[i]%mod;
	NTT(F,len,-1);
	for(int i=0;i<Q;++i)
		ans[i]+=F[i+Q];
}
int main(){
	for(int i=0;i<Q;++i)
		if(b[(a[1]+i)%Q])ans[i]++;
	for(int i=2;i<=n;++i)
		t[a[i-1]][a[i]]++;
	for(int p=0;p<Q;++p)
		solve(p);
	return 0;
}
```
::::

---

### 题解 4：题解：AT_abc471_g [ABC471G] Caeser Syllables

- 作者：Wxb2010（UID 1415227）
- 发布时间：2026-08-16 10:20
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/igk5gmqq

# 前言

本题可以用 $O(n+K^3)$ 简单实现通过，也可以 NTT 优化到 $O(n+K^2\log{K})$。

然而赛时由于不会 F 导致心态有点炸，最后写的时候脑子里和浆糊一样，没能调出来。

# 解题

## 初步转化

首先这个连续段很抽象，很难统计。考虑一点经典手法：点边容斥。

即我们统计有多少个元音，再减去 $i,i+1$ 都是元音的边的条数。

前者是好做的，可以 $O(K)$ 计数，然后每次计算时 $O(K)$ 统计，复杂度 $O(K^2)$。重点考虑后者。

## 分析

下面的下标请自动对 $K$ 取模。

记 $D_{t,i}$ 表示原序列中为 $(i,i+t)$ 的邻项的对数，则 $(A_i,A_{i+1})$ 对 $D_{A_{i+1}-A_i,A_i}$ 有 $1$ 的贡献。

记 $F_{t,i}$ 表示 $(i,i+t)$ 对是否有贡献，这取决于 $V_{i+t}\land V_i$。

上面一部分可以 $O(n+K^2)$ 完成。

那么 $i$ 时刻时，边贡献 $d_i=\sum_{t=0}^{K-1}\sum_{j=0}^{K-1}F_{t,j+i}\times D_{t,j}$，这就是一个 $O(K^3)$ 的计算方法。

这样实现起来较慢，不清楚是否能够通过（听说有用 bitset 被卡常的），考虑一点简单的常数优化。

## 常数优化做法

如果你会 SIMD，可以前往[官方题解](https://atcoder.jp/contests/abc471/editorial/24395)学习，当然，我们并不需要这种东西。

发现 $F$ 的取值只有 $0,1$，还是做乘法，那完全可以换成 $0,-1$ 并做按位与，同时 $F$ 第二维复制一遍，这样 $O(K^3)$ 计算时下标就不必取模了。

于是，一份 [790ms](https://atcoder.jp/contests/abc471/submissions/78451226) 的代码完成了。AT 神机一秒 $1.5\times 10^{10}$ 了。

## 多项式科技做法

重写一下式子：$d_i=\sum_{t=0}^{K-1}\sum_{j=0}^{K-1}F_{t,j+i}\times D_{t,j}$。

发现第二维是一个差项卷积，考虑枚举 $t$，做差项卷积即可做到 $O(K^2\log{K})$。

但是由于 NTT 常数大，这个做法也要 [603ms](https://atcoder.jp/contests/abc471/submissions/78448969)。

---

### 题解 5：题解：AT_abc471_g [ABC471G] Caeser Syllables

- 作者：Qiuliyang（UID 1303297）
- 发布时间：2026-08-18 20:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/zocr08e1

# 题解：AT_abc471_g [ABC471G] Caeser Syllables

我声称多项式才是正解。

## 思路

注：下文有关 $a_i$ 的加减都是在模 $K$ 意义下的。

考虑转化计数，计数区间开头，转化为：

$$\large ans_i = \sum_{j=2}^n (v_{a_{j-1}+i} = 0 \land v_{a_j+i} = 1)$$

然后发现这样不好记数，因为 $n$ 太大了，我们不想要它出现，不妨拆贡献：

$$\large ans_i = \sum_{0 \le x,y < k} ((v_{x+i} = 0 \land v_{x+y+i} = 1) \times (\sum_{j=2}^n (a_{j-1} = x \land a_j = x+y)))$$

虽然这样看起来更复杂了，但是前面那个 $\sum$ 是可以 $O(k^2)$ 的时间和空间预处理的，而且后面那个 $\sum$ 也是可以 $O(n)$ 时间，$O(k^2)$ 空间预处理的！我们分别记其位 $st_{x+i,y}$ 和 $cnt_{x,y}$。

然后就是：

$$\large ans_i = \sum_{0 \le x,y < k} st_{x+i,y} \times cnt_{x,y}$$

这和多项式卷积的形式很像，枚举 $y$ ，把 $st,cnt$ 其中一个翻转就成了多项式卷积的形式。

然后就结束了，FFT 和 NTT 都可以。

时间复杂度是 $O(N + K^2\log K)$ 的。

## AC code
:::success[NTT code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
typedef unsigned long long ull;
const int mod = 998244353;
int n,k,seed,m,b[100005],v[2305],a[7000005],N,rev[10005],f[10005],p[10005],ans[2305],h[2305][2305],g[2305][2305];
int ksm(int a,int b)
{
	int ans = 1;
	while(b)
	{
		if(b % 2) ans = ans * a % mod;
		a = a * a % mod;
		b /= 2;
	}
	return ans;
}
void get()
{
	ull p = 1;
	for(int i = 1; i <= 32; i++) p *= 2;
	ull state = seed;
	for(int i = 1; i <= n; i++)
	{
		if(i <= m) a[i] = b[i];
		else
		{
			ull x = (((state >> 18) ^ state) >> 27) % p;
			ull r = state >> 59;
			ull y = ((x >> r) + (x << (32-r))) % p;
			a[i] = y % k;
			state = (state * 6364136223846793005+2026081520260815);
		}
	}
	N = 8192;
	for(int i = 0; i < N; i++)
	{
		rev[i] = (rev[i>>1]>>1) | (N>>1)*(i&1);
	}
}
void ntt(int *a,int mode)
{
	for(int i = 0; i < N; i++) if(i < rev[i]) swap(a[i],a[rev[i]]);
	for(int len = 1; len < N; len *= 2)
	{
		int wn = ksm(3,(mod-1)/2/len);
		if(mode == -1) wn = ksm(wn,mod-2);
		for(int st = 0; st < N; st += 2*len)
		{
			int w = 1;
			for(int i = st; i < st+len; i++)
			{
				int x = a[i],y = w * a[i+len] % mod;
				a[i] = (x+y)%mod,a[i+len] = (x-y+mod)%mod;
				w = w * wn % mod;
			}
		}
	}
	if(mode == -1)
	{
		int inv = ksm(N,mod-2);
		for(int i = 0; i < N; i++) a[i] = a[i] * inv % mod;
	}
}
signed main()
{
	cin >> n >> k >> seed >> m;
	for(int i = 1; i <= m; i++) cin >> b[i];
	for(int i = 0; i < k; i++) cin >> v[i];
	get();
	for(int i = 1; i < n; i++) h[a[i]][(k+a[i+1]-a[i])%k]++;
	for(int i = 0; i < k; i++)
	{
		for(int j = 0; j < k; j++)
		{
			g[i][j] = (!v[i] && v[(i+j)%k]);
		}
	}
	for(int j = 0; j < k; j++)
	{
		memset(f,0,sizeof(f));
		memset(p,0,sizeof(p));
		for(int i = 0; i < k; i++) f[(k-i)%k] = h[i][j];
		for(int i = 0; i < k; i++) p[i] = g[i][j];
//		for(int i = 0; i < k; i++) cout << f[i] << " ";
//		cout << endl;
//		for(int i = 0; i < k; i++) cout << p[i] << " ";
//		cout << endl;
		ntt(f,1);
		ntt(p,1);
		for(int i = 0; i < N; i++) f[i] = f[i] * p[i] % mod;
		ntt(f,-1);
		for(int i = k; i < 2*k; i++) f[i-k] += f[i];
		for(int i = 0; i < k; i++) ans[i] += f[i];
//		for(int i = 0; i < k; i++) cout << ans[i] << " ";
//		cout << endl << endl;
	}
	for(int i = 0; i < k; i++)
	{
		if(v[(a[1]+i)%k]) ans[i]++;
	}
	for(int i = 0; i < k; i++) cout << ans[i] << endl;
	return 0;
}
```

:::

:::success[FFT code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
typedef unsigned long long ull;
const double pi = acos(-1.0);
const int mod = 998244353;
int n,k,seed,m,b[100005],v[2305],a[7000005],N,rev[10005],ans[2305],h[2305][2305],g[2305][2305];
complex<double> f[10005],p[10005];
int ksm(int a,int b)
{
	int ans = 1;
	while(b)
	{
		if(b % 2) ans = ans * a % mod;
		a = a * a % mod;
		b /= 2;
	}
	return ans;
}
void get()
{
	ull p = 1;
	for(int i = 1; i <= 32; i++) p *= 2;
	ull state = seed;
	for(int i = 1; i <= n; i++)
	{
		if(i <= m) a[i] = b[i];
		else
		{
			ull x = (((state >> 18) ^ state) >> 27) % p;
			ull r = state >> 59;
			ull y = ((x >> r) + (x << (32-r))) % p;
			a[i] = y % k;
			state = (state * 6364136223846793005+2026081520260815);
		}
	}
	N = 8192;
	for(int i = 0; i < N; i++)
	{
		rev[i] = (rev[i>>1]>>1) | (N>>1)*(i&1);
	}
}
void fft(complex<double> *a,int mode)
{
	for(int i = 0; i < N; i++) if(i < rev[i]) swap(a[i],a[rev[i]]);
	for(int len = 1; len < N; len *= 2)
	{
		complex<double> wn(cos(pi/len),mode*sin(pi/len));
		for(int st = 0; st < N; st += 2*len)
		{
			complex<double> w(1,0);
			for(int i = st; i < st+len; i++)
			{
				int j = i + len;
				complex<double> x = a[i],y = w*a[j];
				a[i] = x+y,a[j] = x-y;
				w *= wn;
			}
		}
	}
	if(mode == -1)
	{
		for(int i = 0; i < N; i++) a[i] /= N;
	}
}
signed main()
{
	cin >> n >> k >> seed >> m;
	for(int i = 1; i <= m; i++) cin >> b[i];
	for(int i = 0; i < k; i++) cin >> v[i];
	get();
	for(int i = 1; i < n; i++) h[a[i]][(k+a[i+1]-a[i])%k]++;
	for(int i = 0; i < k; i++)
	{
		for(int j = 0; j < k; j++)
		{
			g[i][j] = (!v[i] && v[(i+j)%k]);
		}
	}
	for(int j = 0; j < k; j++)
	{
		memset(f,0,sizeof(f));
		memset(p,0,sizeof(p));
		for(int i = 0; i < k; i++) f[(k-i)%k] = h[i][j];
		for(int i = 0; i < k; i++) p[i] = g[i][j];
//		for(int i = 0; i < k; i++) cout << f[i] << " ";
//		cout << endl;
//		for(int i = 0; i < k; i++) cout << p[i] << " ";
//		cout << endl;
		fft(f,1);
		fft(p,1);
		for(int i = 0; i < N; i++) f[i] = f[i] * p[i];
		fft(f,-1);
		for(int i = k; i < 2*k; i++) f[i-k] += f[i];
		for(int i = 0; i < k; i++) ans[i] += (int)round(f[i].real());
//		for(int i = 0; i < k; i++) cout << ans[i] << " ";
//		cout << endl << endl;
	}
	for(int i = 0; i < k; i++)
	{
		if(v[(a[1]+i)%k]) ans[i]++;
	}
	for(int i = 0; i < k; i++) cout << ans[i] << endl;
	return 0;
}
```

:::

---

### 题解 6：题解：AT_abc471_g [ABC471G] Caeser Syllables

- 作者：是青白呀（UID 359270）
- 发布时间：2026-08-16 21:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xycp1hmn

给一个不用 NTT 的赛时做法。

满足条件的连续段数目等价于 $V_{a_i}=1$ 且 $V_{a_{i-1}}=0$ 的 $i$ 的数目（特殊处理 $i=1$ 的情况）。

考虑用 $f_{i,j}$ 表示给出的 $V$ 是否满足 $V_i=1$ 且 $V_{(i+j)\bmod K}=0$。预处理 $cnt_{i,j}$ 表示有多少个 $x\ge 2$ 满足 $a_x=j$ 且 $a_{x-1}=i$。则进行 $t$ 次位移操作后，答案为 $\sum_{i=0}^{k-1}\sum_{j=0}^{k-1}cnt_{(i-t+k)\bmod k,(j-t+k)\bmod k}\times f_{j,(i-j+k)\bmod k}$。这样做的复杂度为 $O(K^3)$，难以通过。

考虑利用 bitset 去除一些常数。我们设阈值 $B$，给出下面两种做法：

- 当 $cnt_{i,j}>B$ 时，这样的值对一共只有最多 $\frac NB$ 个。我们枚举这些 pair，在 $f$ 中暴力查询。复杂度 $O(\frac{NK}B)$。

- 当 $cnt_{i,j}\le B$ 时，我们开 $B$ 个 bitset，第 $l$ 个 bitset $exi_{i,l,j}$ 表示 $cnt_{(i+j)\bmod k,i}$ 是否大于等于 $l$。这样每一个 $cnt$ 都被拆分成了 $cnt$ 个 bitset 中的 1，每次只需把每个 bitset 和 $f$ 按位与并求出 count 即可。复杂度 $O(\frac{k^3B}{w})$。

理论上，取 $B=8$ 即为复杂度最小值。在 4s 的时限下不难通过。事实上由于除前 $M$ 个数以外的 $a_i$ 随机，这个做法只跑了不到 2s。 

[AC 记录。](https://atcoder.jp/contests/abc471/submissions/78442500)

进一步思考，基于数据随机的特性，我们可以对序列 $a$ 的前 $M$ 个数执行第 $1$ 种做法，对后面的序列执行第 $2$ 种做法。由于数据随机，相同的 pair 必然不多，要开的 bitset 数目也不会多。但笔者并未实现这种做法，读者可以自行尝试。

下面的代码中取 $B=8$，相对比较好写。

```cpp
#include<bits/stdc++.h>
#define rep(i,j,k) for(int i=j;i<=k;i++)
#define repp(i,j,k) for(int i=j;i>=k;i--)
#define pii pair<int,int>
#define mp make_pair
#define fir first
#define sec second
#define ls(x) (x<<1)
#define rs(x) ((x<<1)|1)
#define lowbit(i) (i&-i)
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
const int N=7e6+5,M=2305,inf=1e18+7,mo=998244353;
const double PI=acos(-1),eps=1e-9;
void read(int &p){
    int x=0,w=1;
    char ch=getchar();
    while(!isdigit(ch)){
        if(ch=='-')w=-1;
        ch=getchar();
    }
    while(isdigit(ch)){
        x=(x<<3)+(x<<1)+ch-'0';
        ch=getchar();
    }
    p=x*w;
}
int n,k,m,B=8;
ull sd;
bitset<M>exi[M][12],f[M];
int a[N],b[N],cnt[M][M];
int vis[M];
struct node{
    int x,l,v;
};
vector<node>v;
signed main(){
    read(n),read(k),cin>>sd,read(m);
    ull st=sd;
    rep(i,1,n){
        if(i<=m)read(b[i]),a[i]=b[i];
        else{
            ull x=(((st>>18ull)^st)>>27ull)%(1ll<<32);
            ull r=st>>59ull;
            ull y=((x>>r)+(x<<(32ull-r)))%(1ll<<32);
            a[i]=y%k;
            st=(st*6364136223846793005ull)+2026081520260815ull;
        }
    }
    rep(i,0,k-1)
        read(vis[i]);
    rep(i,2,n)
        cnt[a[i-1]][a[i]]++;
    rep(i,0,k-1){
        rep(j,0,k-1){
            if(cnt[i][j]>B)v.push_back({j,(i-j+k)%k,cnt[i][j]});
            else{
                rep(l,1,cnt[i][j])
                    exi[j][l][(i-j+k)%k]=1;
            }
        }
    }
    rep(i,0,k-1){
        rep(j,0,k-1){
            f[i][j]=(vis[i]&&!vis[(i+j)%k]);
        }
    }
    rep(t,0,k-1){
        int ans=0;
        for(auto j:v){
            if(f[(j.x+t)%k][j.l])ans+=j.v;
        }
        rep(l,1,B){
            rep(i,0,k-1)
                ans+=(exi[i][l]&f[(i+t)%k]).count();
        }
        if(vis[(a[1]+t)%k])ans++;
        printf("%d\n",ans);
    }
}
```

---

### 题解 7：题解：AT_abc471_g [ABC471G] Caeser Syllables

- 作者：chrispang（UID 786127）
- 发布时间：2026-08-22 07:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/po5cvlp6

对于指定的位移 $k$，字符串 $A'$ 的音节数 $f(k)$ 可以表示为：

$$
f(k) = V_{(A_1 + k) \bmod K} + \sum_{i=1}^{N-1} \big[ V_{(A_{i+1} + k) \bmod K} = 1 \text{ 且 } V_{(A_i + k) \bmod K} = 0 \big]
$$

利用代数变形展开判定条件，注意到 $V \in \{0, 1\}$：

$$
[V_Y = 1 \text{ 且 } V_X = 0] = V_Y (1 - V_X) = V_Y - V_X V_Y
$$

将展开式代入原式，将其拆分为以下三部分贡献：

1. **首项贡献**：$\displaystyle V_{(A_1 + k) \bmod K}$，可以在 $\mathcal{O}(K)$ 的时间复杂度内求出。
2. **单字符贡献**：$\displaystyle \sum_{y=0}^{K-1} \text{in}[y] V_{(y + k) \bmod K}$，其中 $\text{in}[y]$ 表示字符 $y$ 在序列 $A_2, A_3, \dots, A_N$ 中出现的次数，可以通过 $\mathcal{O}(K^2)$ 枚举所有 $k$ 求解。
3. **相邻对贡献（负贡献）**：$\displaystyle -\sum_{x=0}^{K-1}\sum_{y=0}^{K-1} C(x, y) V_{(x + k) \bmod K} V_{(y + k) \bmod K}$，其中 $C(x, y)$ 为相邻符号对 $(x, y)$ 在原序列中的出现次数。

直接计算第三部分需要 $\mathcal{O}(K^3)$ 的时间复杂度，无法通过本题，因此考虑进行 FFT 优化。

----

FFT 优化与卷积转化。

我们定义 $R_{x, k} = \sum_{y=0}^{K-1} C_{x, y} V_{(y + k) \bmod K}$。若固定 $x$，这一项实际上是矩阵 $C$ 的第 $x$ 行与数组 $V$ 的循环互相关。

为了将其转化为标准的多项式卷积（线性卷积），我们需要做如下预处理：
- 将 $C$ 的第 $x$ 行**翻转**，构造多项式 $P(j) = C_{x, K - 1 - j}$。
- 将 $V$ 数组循环延长一倍，构造多项式 $Q(i) = V_{i \bmod K}$。

这样，两者的线性卷积第 $m$ 项为：
$$
\text{Res}_m = \sum_{j} P(j) \cdot Q(m - j)
$$

将 $C$ 和 $V$ 的定义代入：
$$
\text{Res}_m = \sum_{j=0}^{K-1} C_{x, K - 1 - j} \cdot V_{(m - j) \bmod K}
$$

进一步，令 $m = K - 1 + p$（其中 $p$ 为偏移量）：
$$
\text{Res}_{K - 1 + p} = \sum_{j=0}^{K-1} C_{x, K - 1 - j} \cdot V_{(K - 1 + p - j) \bmod K}
$$

最后，令变量代换 $y = K - 1 - j$，当 $j$ 从 $0$ 变到 $K-1$ 时，$y$ 恰好从 $K-1$ 变到 $0$，上式化简为：
$$
\text{Res}_{K - 1 + p} = \sum_{y=0}^{K-1} C_{x, y} \cdot V_{(y + p) \bmod K}
$$

这正是我们需要的 $R_{x, p}$！

所以最后注意一下 $p$ 就好了。

---

[Submission Code](https://atcoder.jp/contests/abc471/submissions/78458006)

---

